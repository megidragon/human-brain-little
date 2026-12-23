# -*- coding: utf-8 -*-
"""
Neuroquímica en tiempo de ejecución (transmisión por volumen).

Cada par (región del atlas, hemisferio) es un COMPARTIMENTO con una
concentración de cada sustancia.  Las neuronas moduladoras no hacen sinapsis
rápidas: al disparar liberan su transmisor en los compartimentos que inervan

        dC/dt = liberación - C / tau          (liberación ∝ tasa de disparo)

normalizado de modo que con disparo tónico C = densidad de inervación.

Los receptores convierten la concentración en un efecto sobre cada población:

        activación = (C + A·K) / (C + A·K + K·ant)
        corriente  = densidad · I · (activación - activación tónica)
        ganancia   = 1 + densidad · g · (activación - activación tónica)

de forma que en el estado tónico sin fármacos el efecto es exactamente cero y
lo que actúa son las DESVIACIONES (ráfagas, pausas, fármacos, lesiones).

Señales de aprendizaje derivadas de la química (hipótesis del modelo; ver
docs/NEUROQUIMICA.md):
  * dopamina  -> tercer factor: consolida o invierte la traza de elegibilidad
                 de las sinapsis corticoestriatales (D1: +, D2: -);
  * serotonina-> escala la duración de la traza de elegibilidad (paciencia) y,
                 en sus aumentos fásicos, actúa como oponente aversivo;
  * acetilcolina y noradrenalina -> puerta de la plasticidad hebbiana (STDP);
  * opioides, serotonina y noradrenalina descendentes -> compuerta presináptica
    del dolor.
"""
import numpy as np

from . import nucleo as nk
from .genoma.base import TIPOS


class Neuroquimica:
    TAU_ELEG = 600.0      # ms: vida de la traza de elegibilidad con serotonina tónica
    TAU_REF = 8000.0      # ms: adaptación de la referencia de dopamina («lo esperado»)
    TAU_SUBE = 300.0      # ms: con qué se compara la dopamina para saber si está subiendo (sube_da)
    K_ACH = 0.6           # peso de la acetilcolina en la puerta de la STDP
    K_NA = 0.4            # peso de la noradrenalina en la puerta de la STDP
    K_5HT_AVERSIVO = 0.5  # peso del aumento fásico de serotonina como oponente de la dopamina
    T_CONS = 50.0         # ms entre consolidaciones

    def __init__(self, red):
        Q = red.genoma.quimica
        self.red = red
        self.Q = Q
        self.sus = list(Q.SUSTANCIAS)
        self.s_idx = {s: i for i, s in enumerate(self.sus)}
        S = len(self.sus)
        P = red.n_pop

        # ---------------------------------------------------------- compartimentos
        comp = {}
        self.comp_de_pob = np.zeros(P, np.int64)
        for i, p in enumerate(red.pobs):
            self.comp_de_pob[i] = comp.setdefault((p.region, p.hemisferio), len(comp))
        self.c_idx = comp
        self.comps = list(comp)
        C = len(comp)
        regiones = sorted({r for r, _ in comp})
        self.sin_compartimento = set()

        # ---------------------------------------------------------- liberación
        fuentes = {}
        entradas = []                       # (s, c, fuente local, peso)
        self.liberadores = {s: [] for s in self.sus}
        for sus, patron, lat, regs in Q.LIBERACION:
            s = self.s_idx[sus]
            orig = [red.idx[n] for n in red.buscar(patron)]
            if not orig:
                raise ValueError(f'LIBERACION: ninguna población casa con {patron}')
            self.liberadores[sus].append(patron)
            dens = {}
            for r, d in regs.items():
                if r == 'TODO':
                    for x in regiones:
                        dens.setdefault(x, d)
                elif r in Q.GRUPOS_REGION:
                    for x in Q.GRUPOS_REGION[r]:
                        dens.setdefault(x, d)
            for r, d in regs.items():
                if r != 'TODO' and r not in Q.GRUPOS_REGION:
                    dens[r] = d
            for r in dens:
                if r not in regiones:
                    self.sin_compartimento.add(r)
            hem = {i: red.pobs[i].hemisferio for i in orig}
            for (reg, h), c in comp.items():
                d = dens.get(reg)
                if not d:
                    continue
                if lat == 'ipsi' and h != 'M':
                    fu = [i for i in orig if hem[i] in (h, 'M')]
                else:
                    fu = orig
                for i in fu:
                    entradas.append((s, c, fuentes.setdefault(i, len(fuentes)), d / len(fu)))
        F = len(fuentes)
        self.fuentes = np.array(list(fuentes), np.int64)
        self.M = np.zeros((S * C, F))
        for s, c, f, w in entradas:
            self.M[s * C + c, f] += w
        self.C0 = self.M.sum(axis=1).reshape(S, C)           # concentración tónica
        self.n_f = red.pop_n[self.fuentes].astype(np.float64)
        self.r0_f = np.maximum(red.pp_obj[self.fuentes].astype(np.float64), 0.1)
        self.cu_prev = red.pop_cuenta[self.fuentes].copy()
        self.rel_f = np.ones(F)

        self.tau = np.array([Q.SUSTANCIAS[s]['tau'] for s in self.sus])
        self.f_rec = np.ones(S)             # factor de recaptación (fármacos)
        self.f_lib = np.ones(S)             # factor de liberación (fármacos)
        self.C = self.C0.copy()
        self.extra = np.zeros((S, C))       # aporte exógeno (inyecciones)
        self.ado_lento = None               # con cuerpo: nivel de adenosina que marca la presión de sueño (sueno.py)
        self.acum = np.zeros((S, C))        # integral de C (para medias por ventana)
        self.n_acum = 0
        self.S, self.NC = S, C

        # ---------------------------------------------------------- receptores
        self.rec = list(Q.RECEPTORES)
        self.r_idx = {r: i for i, r in enumerate(self.rec)}
        R = len(self.rec)
        self.r_sus = np.array([self.s_idx[Q.RECEPTORES[r]['sus']] for r in self.rec], np.int64)
        self.r_K = np.array([Q.RECEPTORES[r]['K'] for r in self.rec])
        self.r_I = np.array([Q.RECEPTORES[r]['I'] for r in self.rec])
        self.r_g = np.array([Q.RECEPTORES[r]['gan'] for r in self.rec])
        self.agon = np.zeros(R)             # ocupación añadida por agonistas (en unidades de K)
        self.antag = np.ones(R)             # factor competitivo sobre K
        dens = np.zeros((P, R))
        for i, p in enumerate(red.pobs):
            for r, d in Q.PERFIL.get(TIPOS[p.tipo].clase, {}).items():
                dens[i, self.r_idx[r]] = d
        self.dens = dens
        self.dens_I = dens * self.r_I[None, :]
        self.dens_g = dens * self.r_g[None, :]
        c0r = self.C0[self.r_sus]                                    # R x C
        self.act0 = c0r / (c0r + self.r_K[:, None])                  # activación tónica
        self.act = self.act0.copy()

        # ---------------------------------------------------------- señales de aprendizaje
        self.comp_dst = self.comp_de_pob[red.pr_dst]
        self.comp_src = self.comp_de_pob[red.pr_src]
        self.q_da = red.lista_da.astype(np.int64)
        self.sig_da = np.where(red.pr_regla[self.q_da] == nk.R_DA_D2, -1.0, 1.0)
        self.q_stdp = np.nonzero(red.pr_regla == nk.R_STDP)[0]
        self.q_nmda = np.nonzero(red.pr_canal == nk.C_NMDA)[0]      # vías con componente NMDA propio
        self.i_da, self.i_5ht = self.s_idx['DA'], self.s_idx['5HT']
        self.i_ach, self.i_na = self.s_idx['ACh'], self.s_idx['NA']
        self.ref_da = self.C0[self.i_da].copy()
        self.ref_5ht = self.C0[self.i_5ht].copy()
        self.d_da = np.zeros(C)             # desviación relativa de dopamina (error de predicción)
        self.plast = 1.0                    # factor global de plasticidad (desarrollo > 1)
        self.k_da = 1.0
        self.banda_da = 0.0     # ensayo de la memoria (Cerebro.activar_memoria): 0 = como siempre
        self.banda_na = 0.0
        self.banda_global = 0.0             # > 0: el permiso lo da la dopamina de todo el cerebro a la vez
        self.tau_media_da = 0.0             # ms; > 0: a la señal que escribe se le resta su media reciente
        self._d_media = None
        self.sube_da = 0.0                  # > 0: la compuerta se cierra también mientras la dopamina sube
        self._d_lento = None
        self.d_escribe = None
        self.d_fasica = None
        self.fase_da = None
        self._d_global = 0.0
        self.permiso = None
        self.permiso_n = 0
        self.traza_fija = None              # si no es None, vida de la traza de elegibilidad impuesta (ms)
        # compuerta presináptica
        pre = {}
        for patron, receptor, coef in Q.PRESINAPTICA:
            ids = {red.idx[n] for n in red.buscar(patron)}
            for q in np.nonzero(np.isin(red.pr_src, list(ids)))[0]:
                pre.setdefault(int(q), []).append((self.r_idx[receptor], coef))
        self.q_pre = np.array(sorted(pre), np.int64)
        self.pre_r = [np.array([r for r, _ in pre[q]], np.int64) for q in self.q_pre]
        self.pre_c = [np.array([c for _, c in pre[q]]) for q in self.q_pre]
        self.farmacos = {}
        self._dt = None
        self.aplicar_efectos()

    # ------------------------------------------------------------------
    def tick(self, dt):
        """Avanza la química dt milisegundos (tras haber simulado ese tramo)."""
        red = self.red
        cu = red.pop_cuenta[self.fuentes]
        rel = (cu - self.cu_prev) / (self.n_f * dt * 1e-3 * self.r0_f)
        self.cu_prev = cu
        # tope de la liberación fásica: 15 veces la tónica, pero nunca menos de 4
        # espigas por ciclo (en núcleos de pocas neuronas una sola espiga ya es > 10)
        np.minimum(rel, np.maximum(15.0, 4.0 / (self.n_f * dt * 1e-3 * self.r0_f)), out=rel)
        self.rel_f = rel
        if dt != self._dt:
            self._dt = dt
            self._dec = np.exp(-dt / (self.tau * self.f_rec))[:, None]
        cinf = ((self.M @ rel).reshape(self.S, self.NC) * self.f_lib[:, None] + self.extra) * self.f_rec[:, None]
        if self.ado_lento is not None:
            a = self.s_idx['ADO']
            cinf[a] = (self.C0[a] * self.ado_lento + self.extra[a]) * self.f_rec[a]
        self.C = cinf + (self.C - cinf) * self._dec
        self.acum += self.C
        self.n_acum += 1
        self.aplicar_efectos(dt)

    def aplicar_efectos(self, dt=10.0):
        """Pasa las concentraciones de ahora a la red.  dt: los ms que han pasado desde la última vez, que mueven las
        referencias («lo esperado») y las medias; 0 si no ha pasado tiempo."""
        red = self.red
        # ---- receptores -> corriente y ganancia de cada población
        cr = self.C[self.r_sus]
        num = cr + (self.agon * self.r_K)[:, None]
        self.act = num / (num + (self.r_K * self.antag)[:, None])
        delta = (self.act - self.act0)[:, self.comp_de_pob]          # R x P
        red.pp_imod[:] = np.einsum('pr,rp->p', self.dens_I, delta) + red.pp_iext
        red.pp_gan[:] = np.clip(1.0 + np.einsum('pr,rp->p', self.dens_g, delta), 0.3, 2.5)
        # ---- dopamina: desviación respecto de lo esperado
        c0 = self.C0[self.i_da]
        c = self.C[self.i_da]
        self.ref_da += (c - self.ref_da) * (dt / self.TAU_REF)
        np.clip(self.ref_da, 0.6 * c0, 1.6 * c0, out=self.ref_da)
        hay = c0 > 0
        d = np.zeros_like(c)
        d[hay] = (c[hay] - self.ref_da[hay]) / c0[hay]
        # ---- serotonina: oponente aversivo (solo sus aumentos fásicos) y paciencia
        c05 = self.C0[self.i_5ht]
        c5 = self.C[self.i_5ht]
        self.ref_5ht += (c5 - self.ref_5ht) * (dt / self.TAU_REF)
        np.clip(self.ref_5ht, 0.6 * c05, 1.6 * c05, out=self.ref_5ht)
        hay5 = c05 > 0
        rel5 = np.ones_like(c5)
        rel5[hay5] = c5[hay5] / c05[hay5]
        fas5 = np.zeros_like(c5)
        fas5[hay5] = np.maximum(0.0, (c5[hay5] - self.ref_5ht[hay5]) / c05[hay5])
        d = np.clip(d - self.K_5HT_AVERSIVO * fas5 * hay, -1.0, 3.0)
        self.d_da = d
        fase = np.abs(d) > self.banda_da if self.banda_da > 0.0 else None
        if fase is not None and self.sube_da > 0.0:
            # la dopamina que sube ya es el premio que llega: lo que la red hace desde ese momento (la reacción a la
            # gota: la cara que la chupa, el cuerpo que se para) no lo ha ganado, y no deja marca.  Sin esto la
            # compuerta se cerraba unas décimas de segundo tarde y cada premio reforzaba la reacción al premio
            if self._d_lento is None:
                self._d_lento = d.copy()
            self._d_lento += (d - self._d_lento) * min(1.0, dt / self.TAU_SUBE)
            fase = fase | ((d - self._d_lento) > self.sube_da)
        if fase is not None and self.q_da.size:      # la compuerta de la marca: dopamina en fase en el destino
            red.pr_puerta[self.q_da] = fase[self.comp_dst[self.q_da]]
        self.fase_da = fase
        if self.banda_da > 0.0:                      # ensayo: solo escribe la dopamina fásica (activar_memoria)
            d = np.sign(d) * np.maximum(np.abs(d) - self.banda_da, 0.0)
            self.d_fasica = d                        # solo las subidas y bajadas claras, sin restar la media
            if self.tau_media_da > 0.0:
                # el premio esperado no enseña: a la señal se le resta su media del último rato (el premio
                # medio reciente), así que con premios frecuentes la suma de lo que escribe es cero y solo
                # queda lo que distingue a las sinapsis que estaban marcadas cuando llegó (Niv y otros 2007)
                if self._d_media is None:
                    self._d_media = np.zeros_like(d)
                self._d_media += (d - self._d_media) * (dt / self.tau_media_da)
                d = d - self._d_media
        self.d_escribe = d                           # la señal de dopamina que escribe, por compartimento
        if self.permiso is not None and self.banda_global > 0.0:
            # ensayo: permiso global.  La media de la señal de dopamina de todos los sitios que la reciben,
            # suavizada 300 ms; el ruido de cada lado es independiente y se promedia, el premio llega a los dos
            self._d_global += (float(self.d_da[hay].mean()) - self._d_global) * (dt / 300.0)
            if dt > 0.0:
                self.permiso += min(1.0, max(abs(self._d_global) - self.banda_global, 0.0))
                self.permiso_n += 1
        elif self.permiso is not None and dt > 0.0:  # ensayo: lo que autoriza a consolidar el peso lento
            cna = self.C0[self.i_na]
            fna = np.zeros_like(d)
            hna = cna > 0
            fna[hna] = np.maximum(self.C[self.i_na][hna] / cna[hna] - 1.0 - self.banda_na, 0.0)
            self.permiso += np.minimum(1.0, np.abs(d) + fna)
            self.permiso_n += 1
        q = self.q_da
        if q.size:
            cd = self.comp_dst[q]
            red.pr_fda[q] = self.k_da * self.plast * red.pr_eta0[q] * self.sig_da * d[cd]
            tau_e = self.TAU_ELEG * np.clip(rel5[cd], 0.3, 3.0)
            if self.traza_fija is not None:          # contrafactual: vida de la traza impuesta (ms)
                tau_e = np.full_like(tau_e, self.traza_fija)
            red.pr_dece[q] = np.exp(-self.T_CONS / tau_e)
        # ---- acetilcolina y noradrenalina: puerta de la plasticidad hebbiana
        m = np.ones(self.NC)
        for i, k in ((self.i_ach, self.K_ACH), (self.i_na, self.K_NA)):
            c0x = self.C0[i]
            h = c0x > 0
            m[h] += k * (self.C[i][h] / c0x[h] - 1.0)
        np.clip(m, 0.25, 3.0, out=m)
        self.puerta = m
        red.pr_eta[:] = red.pr_eta0 * self.plast
        red.pr_eta[self.q_stdp] *= m[self.comp_dst[self.q_stdp]]
        # ---- compuerta presináptica (dolor)
        if self.q_pre.size:
            relact = (self.act - self.act0) / np.maximum(self.act0, 1e-3)
            for k, qq in enumerate(self.q_pre):
                g = 1.0 + float(np.dot(self.pre_c[k], relact[self.pre_r[k], self.comp_src[qq]]))
                red.pr_gan[qq] = min(2.0, max(0.1, g))

    # ------------------------------------------------------------------
    def farmaco(self, nombre, dosis=1.0):
        """Aplica un fármaco de la tabla FARMACOS (dosis 1 = efecto de referencia)."""
        f = self.Q.FARMACOS[nombre]
        self.farmacos[nombre] = self.farmacos.get(nombre, 0.0) + dosis
        self._recalcular_farmacos()
        return f['doc']

    def retirar_farmacos(self):
        self.farmacos = {}
        self._recalcular_farmacos()

    def _recalcular_farmacos(self):
        red = self.red
        self.f_rec[:] = 1.0
        self.f_lib[:] = 1.0
        self.agon[:] = 0.0
        self.antag[:] = 1.0
        gaba = nmda = 1.0
        for nombre, dosis in self.farmacos.items():
            f = self.Q.FARMACOS[nombre]
            for s, x in f.get('recaptacion', {}).items():
                self.f_rec[self.s_idx[s]] *= max(0.05, 1.0 + (x - 1.0) * dosis)
            for s, x in f.get('liberacion', {}).items():
                self.f_lib[self.s_idx[s]] *= max(0.0, 1.0 + (x - 1.0) * dosis)
            for r, x in f.get('agonista', {}).items():
                self.agon[self.r_idx[r]] += x * dosis
            for r, x in f.get('antagonista', {}).items():
                self.antag[self.r_idx[r]] *= max(1.0, 1.0 + (x - 1.0) * dosis)
            gaba *= max(0.1, 1.0 + (f.get('gaba_a', 1.0) - 1.0) * dosis)
            nmda *= max(0.0, 1.0 + (f.get('nmda', 1.0) - 1.0) * dosis)
        red.pp_ginh[:] = gaba
        red.pp_kn[:] = red.kn0 * nmda
        red.pr_gan[self.q_nmda] = nmda      # el bloqueo alcanza también a las vías declaradas con canal NMDA
        self._dt = None

    def a_tonico(self):
        """Pone todas las concentraciones en su nivel tónico (modulación nula)."""
        self.C[...] = self.C0 * self.f_rec[:, None] * self.f_lib[:, None]
        self.ref_da[...] = self.C[self.i_da]
        self.ref_5ht[...] = self.C[self.i_5ht]
        self.cu_prev = self.red.pop_cuenta[self.fuentes].copy()
        self.aplicar_efectos()

    def calibrar(self, tasas_hz, margen=0.6):
        """Toma como tasa tónica de referencia de cada núcleo liberador su tasa
        de reposo medida (acotada a ±60 % de la nominal), de modo que en reposo
        las concentraciones queden en su nivel tónico y la modulación sea nula."""
        nominal = np.maximum(self.red.pp_obj[self.fuentes].astype(np.float64), 0.1)
        self.r0_f = np.clip(tasas_hz[self.fuentes], (1.0 - margen) * nominal, (1.0 + margen) * nominal)

    def inyectar(self, sustancia, cantidad, region=None, hemisferio=None):
        """Aporte exógeno sostenido (en unidades de concentración tónica) a los
        compartimentos indicados; cantidad = 0 lo retira."""
        s = self.s_idx[sustancia]
        for (reg, h), c in self.c_idx.items():
            if (region is None or reg == region) and (hemisferio is None or h == hemisferio):
                self.extra[s, c] = cantidad

    # ------------------------------------------------------------------
    def nivel(self, sustancia, region=None, hemisferio=None, C=None):
        """Concentración relativa a la tónica (1 = basal), media de los
        compartimentos inervados que casan.  `C`: matriz de concentraciones
        alternativa (p. ej. la media de una ventana); por omisión, la actual."""
        C = self.C if C is None else C
        s = self.s_idx[sustancia]
        vals = []
        for (reg, h), c in self.c_idx.items():
            if (region is None or reg == region) and (hemisferio is None or h == hemisferio):
                if self.C0[s, c] > 0:
                    vals.append(C[s, c] / self.C0[s, c])
        return float(np.mean(vals)) if vals else float('nan')

    def niveles(self, C=None):
        """Nivel relativo medio de cada sustancia en todo el encéfalo."""
        C = self.C if C is None else C
        out = {}
        for s, nombre in enumerate(self.sus):
            h = self.C0[s] > 0
            out[nombre] = float((C[s][h] / self.C0[s][h]).mean()) if h.any() else float('nan')
        return out

    # lo que lleva la cuenta entre un ciclo y el siguiente y no está en las concentraciones
    FILTROS = ('_d_media', '_d_lento', '_d_global', 'permiso', 'permiso_n', 'ado_lento')

    def estado(self):
        e = dict(C=self.C.copy(), ref_da=self.ref_da.copy(), ref_5ht=self.ref_5ht.copy(),
                 r0_f=self.r0_f.copy())
        for k in self.FILTROS:
            if getattr(self, k) is not None:
                e[k] = np.array(getattr(self, k))
        return e

    def restaurar(self, e, seguir=False):
        """seguir: el estado lleva los filtros y se continúa justo donde se guardó.  Si no (los guardados antes), se
        ponen a cero y las referencias avanzan un ciclo, como siempre."""
        self.C[...] = e['C']
        self.ref_da[...] = e['ref_da']
        self.ref_5ht[...] = e['ref_5ht']
        if 'r0_f' in e:
            self.r0_f = np.array(e['r0_f'], np.float64)
        self.cu_prev = self.red.pop_cuenta[self.fuentes].copy()
        self._d_media = self._d_lento = self.ado_lento = None
        self._d_global = 0.0
        if self.permiso is not None:
            self.permiso[:] = 0.0
            self.permiso_n = 0
        if seguir:
            for k in ('_d_media', '_d_lento'):
                if k in e:
                    setattr(self, k, np.array(e[k], np.float64))
            for k in ('_d_global', 'ado_lento'):
                if k in e:
                    setattr(self, k, float(e[k]))
            if self.permiso is not None and 'permiso' in e:
                self.permiso[:] = e['permiso']
                self.permiso_n = int(e['permiso_n'])
        self.aplicar_efectos(0.0 if seguir else 10.0)
