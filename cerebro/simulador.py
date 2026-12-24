# -*- coding: utf-8 -*-
"""
Simulador: une el motor numérico, la red y la neuroquímica.

    from cerebro import Cerebro
    c = Cerebro(escala=0.02)        # 2 % de los 8 millones de neuronas
    c.desarrollar(30)               # la red se cablea sola (30 s simulados)
    c.madurar()
    base = c.medir(1000)
    c.estimular('ent.gusto.*', 60, grupo='dulce')
    resp = c.medir(500)
    print(resp.tasa('gb.vta.*.DA') / base.tasa('gb.vta.*.DA'))

El tiempo avanza en pasos de 1 ms agrupados en ciclos de 10 ms; al final de
cada ciclo se actualiza la química y, con periodos más largos, la
consolidación por dopamina, la homeostasis, el crecimiento y la poda.

La red puede correr en la CPU (cerebro/nucleo.py, por omisión) o en una
tarjeta NVIDIA (cerebro/gpu.py): Cerebro(..., dispositivo='gpu').  La
química, los sentidos y el resto siguen en la CPU; un estado guardado vale
en los dos.
"""
import fnmatch
import json
import math
import os
import time

import numba
import numpy as np

from . import guardado
from . import nucleo as nk
from .neuroquimica import Neuroquimica
from .red import GR_THETA, PREC_AZAR, Red, tasa_activa
from .sueno import Sueno

CICLO = 10          # ms por ciclo de control

# Recambio al azar de las sinapsis plásticas en el adulto (docs/ARQUITECTURA.md, «La red se cablea sola»).
# Las espinas pequeñas van y vienen en horas o días y las grandes duran meses o años (Kasai y otros 2003;
# Holtmaat y otros 2005): la probabilidad de que una espina desaparezca baja con su tamaño (Yasumatsu y otros
# 2008), y el tamaño sigue a la fuerza de la sinapsis (Matsuzaki y otros 2004).  Se miden en el reloj lento,
# el del cuerpo si lo hay (Cerebro.compresion_lenta).
VIDA_DEBIL_S = 86400.0          # vida media de la sinapsis que no se ha reforzado: un día
T_LENTO = 1000                  # ms entre dos pasos del peso lento (activar_memoria)
K_ESTABLE = math.log(365.0)     # la reforzada al máximo vive 365 veces más: un año
ETAS = ('eta_e', 'eta_i', 'eta_gr')     # ritmos de la homeostasis (cfg)
FORMATO = 2     # de los estados: con 2 o más se sigue justo donde se guardó; los anteriores no llevaban todos los filtros

# Agrupación de poblaciones en «sistemas» para los informes
SISTEMAS = [
    ('corteza · piramidales', 'ctx.*.L23_IT ctx.*.L5_IT ctx.*.L5_ET ctx.*.L6_CT ctx.*.L4'),
    ('corteza · interneuronas', 'ctx.*.PV ctx.*.SST ctx.*.VIP ctx.*.LAMP5'),
    ('tálamo · relevo', 'tal.*.TC'),
    ('tálamo · reticular', 'tal.trn.*'),
    ('estriado · vía directa (D1)', 'gb.*.dMSN'),
    ('estriado · vía indirecta (D2)', 'gb.*.iMSN'),
    ('pálido externo', 'gb.gpe.*'),
    ('subtalámico', 'gb.stn.*'),
    ('salida GB (GPi/SNr)', 'gb.gpi.* gb.snr.*'),
    ('dopamina (SNc/ATV)', 'gb.snc.*.DA gb.vta.*.DA'),
    ('serotonina (rafe)', 'mes.rafe_*.M.5HT bul.rafe_magno.M.5HT'),
    ('noradrenalina (LC)', 'pon.lc.*.NA'),
    ('acetilcolina (Ch4/septum/PPN)', 'prb.ch4.*.ACh prb.septum.*.ACh mes.ppn.*.ACh'),
    ('histamina y orexina', 'hpt.tmn.*.HIS hpt.lh.*.ORX'),
    ('hipocampo · principales', 'hip.dg.*.granulo hip.ca3.*.pir hip.ca1.*.pir hip.sub.*.pir'),
    ('amígdala', 'amg.*'),
    ('hipotálamo', 'hpt.*'),
    ('mesencéfalo', 'mes.cs.* mes.ci.* mes.pag.* mes.rojo.* mes.frm.* mes.pretecto.*'),
    ('protuberancia y bulbo', 'pon.* bul.*'),
    ('cerebelo · granulosas', 'cbl.*.granulo'),
    ('cerebelo · Purkinje', 'cbl.*.purkinje'),
    ('cerebelo · núcleos profundos', 'cbl.*.glu'),
    ('oliva inferior', 'bul.oliva.*'),
    ('salida · motoneuronas', 'sal.medular.* sal.ocular.* sal.facial.* sal.masticacion.* sal.lengua.* '
                              'sal.faringe.* sal.cuello.* sal.respiracion.*'),
    ('salida · autónoma', 'sal.auto.*'),
    ('salida · neuroendocrina', 'sal.endo.*'),
    ('entradas (receptoras)', 'ent.*'),
]


class Medida:
    """Actividad media en una ventana: tasas por población, grupo o neurona."""

    def __init__(self, cerebro, dur_ms, dc_neurona, dc_pob, C_media):
        self.c = cerebro
        self.dur = dur_ms
        self.dc = dc_neurona
        self.dcp = dc_pob
        self.C = C_media                               # concentraciones medias del tramo
        self.niveles = cerebro.q.niveles(C_media)      # nivel relativo medio de cada sustancia
        r = cerebro.red
        self.hz_pob = dc_pob / (np.maximum(r.pop_n, 1) * dur_ms * 1e-3)

    def tasa(self, patron, grupo=None):
        """Tasa media (Hz) de las neuronas de las poblaciones que casan.

        grupo: nombre de un grupo (p. ej. 'mano'), o un tramo (a, b) del eje
        principal de la población, en fracciones de 0 a 1 (p. ej. la zona de
        la mano en S1), para leer solo una parte de un mapa topográfico."""
        r = self.c.red
        ids = self.c.ids(patron)
        if not len(ids):
            raise KeyError(f'ninguna población casa con {patron}')
        if grupo is None:
            return float(self.dcp[ids].sum() / (r.pop_n[ids].sum() * self.dur * 1e-3))
        s = n = 0
        for i in ids:
            if isinstance(grupo, tuple):
                if r.pop_modo[i] == nk.M_EVENTOS:
                    raise ValueError('las granulosas por eventos no guardan la cuenta por neurona')
                H = int(r.pop_alto[i])
                W = (int(r.pop_n[i]) + H - 1) // H
                a = int(r.pop_ini[i]) + int(round(grupo[0] * W)) * H
                b = min(int(r.pop_ini[i + 1]), int(r.pop_ini[i]) + max(int(round(grupo[0] * W)) + 1,
                                                                    int(round(grupo[1] * W))) * H)
            else:
                a, b = r.rango(r.nombres[i], grupo)
            s += int(self.dc[a:b].sum())
            n += b - a
        return s / (n * self.dur * 1e-3)

    def por_poblacion(self, patron):
        r = self.c.red
        return {r.nombres[i]: float(self.hz_pob[i]) for i in self.c.ids(patron)}

    def grupos(self, nombre):
        """Tasa (Hz) de cada grupo de una población."""
        r = self.c.red
        out = {}
        ini = int(r.pop_ini[r.idx[nombre]])
        for g, a, b in r.grupos.get(nombre, []):
            out[g] = float(self.dc[ini + a:ini + b].sum() / ((b - a) * self.dur * 1e-3))
        return out

    def neuronas(self, nombre, grupo=None):
        a, b = self.c.red.rango(nombre, grupo)
        return self.dc[a:b] / (self.dur * 1e-3)

    def sistemas(self):
        return {nom: self.tasa(pat) for nom, pat in SISTEMAS}

    def nivel(self, sustancia, region=None, hemisferio=None):
        """Nivel medio (relativo al tónico) de una sustancia durante el tramo."""
        return self.c.q.nivel(sustancia, region, hemisferio, C=self.C)


class Cerebro:
    def __init__(self, escala=0.02, semilla=1, hilos=None, verbose=True, genoma=None, dispositivo=None):
        """dispositivo: 'cpu' o 'gpu' (una tarjeta NVIDIA con CUDA; ver cerebro/gpu.py).  None: el de la
        variable de entorno CEREBRO_DISPOSITIVO, o 'cpu'."""
        from .gpu import normalizar
        self.dispositivo = normalizar(dispositivo)
        if hilos:
            numba.set_num_threads(int(hilos))
        self.verbose = verbose
        self.red = Red(genoma, escala, semilla, hilos, verbose)
        self.gpu = None
        if self.dispositivo == 'gpu':
            from .gpu import MotorGPU
            self.gpu = MotorGPU(self.red, verbose=verbose)
        self.q = Neuroquimica(self.red)
        self.t = 0
        self._t_barrido = 0           # último barrido de las trazas (nucleo.barrer_trazas)
        self.desbordes = 0
        self.ruido_f = 1.0
        self.fase = 'embrion'
        self.estructural = True       # crecimiento y poda activos
        self.aprendizaje = True       # plasticidad sináptica activa
        self.compresion_lenta = 1.0   # segundos del reloj lento por segundo simulado (lo fija el cuerpo)
        self.memoria = None           # ensayo de las reglas que callan y el peso lento (activar_memoria)
        self._syn_l = np.zeros(1, np.float32)
        self._syn_e2 = np.zeros(1, np.float32)   # traza de premio de la segunda etapa (activar_memoria, marca_s)
        self._dec1 = 0.0
        self._s_ld = -1.0                        # signo de la coincidencia inversa en la traza de premio
        self._lista_cov = None
        self._olivas = None                        # qué olivas de las microzonas avisan de un error (activar_memoria, coac_cb)
        self._cons = np.ones(self.red.n_din, np.float32)   # consigna de cada neurona, en proporción a la de su población
        self._k_cons = 0.0
        self._cons_viva = False
        self._expl = None                          # exploración lenta de la corteza motora (activar_memoria, explora)
        self._mapa = None                          # la del mapa muscular (activar_memoria, explora_mapa)
        self._memoria_desde = None                 # cuándo empezó con la memoria del genoma, si no la ha usado aún (guardar)
        self._cfg_viva = None                      # los ritmos de la homeostasis de antes de congelarla
        self.cfg = dict(
            T_CONS=50, T_HOMEO=250, T_CRECER=200, T_PODAR=1000,
            alfa=0.3, eta_e=0.05, eta_i=0.3, eta_gr=0.15,
            t_act=150, p_base=0.25,
        )
        r = self.red
        self._gr_prev = r.pop_cuenta[r.n_pop_din:].copy()
        # el freno de las células de Golgi como control de ganancia (`golgi` en el extra de la población de granulosas, en
        # fracción por ciclo): en décimas de segundo la capa vuelve a su tasa, cambie lo que cambie la entrada
        self._golgi = np.array([p.extra.get('golgi', 0.0) for p in r.pobs[r.n_pop_din:]], np.float64)
        self._golgi_prev, self._golgi_tasa = self._gr_prev.copy(), None
        self._gr_tasa = np.zeros(r.n_pop_gr)
        self._gr_obj = r.pp_obj[r.n_pop_din:].astype(np.float64)
        self._gr_n = r.pop_n[r.n_pop_din:].astype(np.float64)
        self._coordenadas_de_entrada()
        self._cache_ids = {}
        self.registros = []
        self.historia = []            # instantáneas del desarrollo
        self.t_pared = 0.0            # segundos reales gastados en simular
        self._rng = np.random.default_rng(semilla + 12345)
        self.sueno = Sueno(self)      # vigilia, presión de sueño y homeostasis según el estado

    # ================================================================== utilidades
    def ids(self, patron):
        """Índices de las poblaciones que casan con uno o varios patrones (separados por espacio)."""
        if patron not in self._cache_ids:
            out = []
            for pat in patron.split():
                out += [i for i, n in enumerate(self.red.nombres) if fnmatch.fnmatchcase(n, pat)]
            self._cache_ids[patron] = np.array(sorted(set(out)), np.int64)
        return self._cache_ids[patron]

    def al_dia(self, *nombres):
        """Con la red en la GPU, pone al día en la CPU los arrays de la red con esos nombres (todos si no se
        dan) antes de leerlos.  En la CPU no hace nada."""
        if self.gpu is not None:
            self.gpu.bajar(nombres or None)

    def a_la_tarjeta(self, *nombres):
        """Con la red en la GPU, sube los arrays de la red con esos nombres (todos si no se dan) después de
        cambiarlos en la CPU.  En la CPU no hace nada."""
        if self.gpu is not None:
            self.gpu.subir(nombres or None)

    def vigilar(self, idx):
        """Neuronas cuyas espigas se leerán a menudo con `cuentas` (en la GPU se bajan en cada ciclo)."""
        if self.gpu is not None:
            self.gpu.vigilar(idx)

    def cuentas(self, idx):
        """Espigas acumuladas por las neuronas dinámicas o receptoras `idx`."""
        if self.gpu is not None:
            return self.gpu.cuentas(idx)
        return self.red.cuenta[idx]

    def _coordenadas_de_entrada(self):
        """Coordenadas (grupo, x dentro del grupo, y) de cada neurona receptora."""
        r = self.red
        nf = max(1, r.n_fuente)
        self.ent_x = np.zeros(nf, np.float32)
        self.ent_y = np.zeros(nf, np.float32)
        self.entradas = [i for i in range(r.n_pop) if r.pop_modo[i] == nk.M_FUENTE]
        self.tasa_activa = np.zeros(nf, np.float32)
        for i in self.entradas:
            a, n, H = int(r.pop_ini[i]), int(r.pop_n[i]), int(r.pop_alto[i])
            W = (n + H - 1) // H
            s = np.arange(n)
            px = (s // H + 0.5) / W
            g = len(r.grupos.get(r.nombres[i], [])) or 1
            self.ent_x[a:a + n] = (px * g) % 1.0
            self.ent_y[a:a + n] = (s % H + 0.5) / H
            base = r.pobs[i].extra.get('tasa_base', 2.0)
            self.tasa_activa[a:a + n] = tasa_activa(base)

    # ================================================================== estímulos
    def estimular(self, patron, hz=None, grupo=None, centro=None, radio=0.3, factor=None):
        """Fija la tasa (Hz) de neuronas receptoras.

        patron  nombre o patrón de poblaciones de entrada (p. ej. 'ent.tacto.I.cuerpo')
        grupo   grupo topográfico (p. ej. 'mano'); None = toda la población
        centro  (x, y) en [0,1]² dentro del grupo: estimula solo un parche de ese radio
        hz      tasa absoluta; si se omite se usa la tasa «activa» de la población
        factor  alternativa: múltiplo de la tasa basal
        Devuelve el número de neuronas afectadas."""
        r = self.red
        total = 0
        for i in self.ids(patron):
            if r.pop_modo[i] != nk.M_FUENTE:
                raise ValueError(f'{r.nombres[i]} no es una población de entrada')
            nombre = r.nombres[i]
            if grupo is not None and nombre not in r.grupos:
                continue
            if grupo is not None and grupo not in [g for g, _, _ in r.grupos[nombre]]:
                continue
            a, b = r.rango(nombre, grupo)
            sel = slice(a, b)
            if hz is not None:
                valor = np.full(b - a, hz, np.float32)
            elif factor is not None:
                valor = r.tasa_base[sel] * factor
            else:
                valor = self.tasa_activa[sel]
            if centro is not None:
                d2 = (self.ent_x[sel] - centro[0]) ** 2 + (self.ent_y[sel] - centro[1]) ** 2
                m = d2 <= radio * radio
                r.tasa_ent[sel][m] = valor[m]
                total += int(m.sum())
            else:
                r.tasa_ent[sel] = valor
                total += b - a
        return total

    def reposo(self, patron=None):
        """Devuelve las entradas (todas o las que casan) a su tasa basal."""
        r = self.red
        if patron is None:
            r.tasa_ent[:] = r.tasa_base
        else:
            for i in self.ids(patron):
                a, b = r.rango(r.nombres[i])
                r.tasa_ent[a:b] = r.tasa_base[a:b]

    def corriente(self, patron, I):
        """Corriente externa (unidades de Izhikevich) a poblaciones dinámicas:
        equivale a una estimulación directa (I > 0) o a un silenciamiento (I < 0)."""
        self.red.pp_iext[self.ids(patron)] = I
        self.q.aplicar_efectos(0.0)               # no ha pasado tiempo: las referencias de la química no se mueven

    def ambiente_aleatorio(self, p=0.12):
        """«Experiencia» durante el desarrollo: activa parches aleatorios de receptores."""
        r = self.red
        rng = self._rng
        r.tasa_ent[:] = r.tasa_base
        for i in self.entradas:
            nombre = r.nombres[i]
            grupos = [g for g, _, _ in r.grupos.get(nombre, [])] or [None]
            hoja = r.pop_alto[i] > 1 and r.pobs[i].forma == 'hoja'
            for g in grupos:
                if rng.random() >= p:
                    continue
                if hoja:
                    self.estimular(nombre, grupo=g, centro=(rng.random(), rng.random()),
                                   radio=0.2 + 0.3 * rng.random())
                else:
                    self.estimular(nombre, grupo=g)

    # ================================================================== avance
    def avanzar(self, ms):
        """Simula `ms` milisegundos (múltiplo de 10)."""
        r, q, cfg, g = self.red, self.q, self.cfg, self.gpu
        t0 = time.perf_counter()
        if not self.aprendizaje:                     # también en el primer ciclo después de pararlo
            r.pr_eta[:] = 0.0
            r.pr_fda[:] = 0.0
        for _ in range(int(round(ms / CICLO))):
            if g is None:
                self.desbordes += nk.correr(self.t, CICLO, r.semilla, float(self.ruido_f), r.n_fuente,
                                            r.n_din, r.n_pop_din, float(GR_THETA), r.BIN, r.POB, r.PP,
                                            r.PRO, r.SIN, r.EST, r.GRA, r.ANI, r.LUT,
                                            self.memoria['n_rafaga'] if self.memoria else 1, self._s_ld)
            else:
                self.desbordes += g.ciclo(self.t, CICLO, float(self.ruido_f), float(GR_THETA),
                                          self.fase == 'adulto')
            self.t += CICLO
            if not 0 <= self.t - self._t_barrido < nk.BARRIDO:
                if g is None:
                    nk.barrer_trazas(self.t, r.ens, r.gr)
                else:
                    g.barrer(self.t)
                self._t_barrido = self.t
            q.tick(float(CICLO))
            self.sueno.paso(CICLO)
            if self._olivas is not None:
                self._microzonas_paso()
            if not self.aprendizaje:
                r.pr_eta[:] = 0.0
                r.pr_fda[:] = 0.0
            t = self.t
            if t % cfg['T_CONS'] == 0 and r.lista_da.size:
                if g is None:
                    nk.consolidar(r.lista_da, r.pr_fda, r.pr_dece, r.pop_n, r.PRO, r.SIN, self._syn_e2,
                                  self._dec1, r.pr_puerta)
                else:
                    g.consolidar()
            if r.n_pop_gr and self._golgi.any():
                self._golgi_paso(CICLO)
            if self._k_cons > 0.0 and t % cfg['T_CONS'] == 0:
                self._consigna_paso(cfg['T_CONS'])
                if t % 10000 == 0 and self.aprendizaje:
                    self._consigna_reparto()
            if self._expl is not None:
                if t % cfg['T_CONS'] == 0:
                    self._explora_marca(cfg['T_CONS'])
                if t % cfg['T_HOMEO'] == 0:
                    self._explora_paso(cfg['T_HOMEO'])
            if self._mapa is not None:
                if t % cfg['T_CONS'] == 0:
                    self._mapa_marca(cfg['T_CONS'])
                if t % cfg['T_HOMEO'] == 0:
                    self._mapa_paso(cfg['T_HOMEO'])
            if t % cfg['T_HOMEO'] == 0:
                self._homeostasis(cfg['T_HOMEO'])
            if self.memoria and t % T_LENTO == 0:
                self._asentar()
            if self.estructural:
                if t % cfg['T_CRECER'] == 0:
                    if g is None:
                        nk.crecer(t, r.semilla, r.n_din, cfg['t_act'], float(cfg['p_base']), r.BIN, r.POB,
                                  r.PRO, r.CRE, r.SIN, r.hist, r.grado_e, r.grado_i, r.marca,
                                  self._syn_l, self.memoria is not None)
                    else:
                        g.crecer(t, r.semilla, cfg['t_act'], float(cfg['p_base']))
                if t % cfg['T_PODAR'] == 0:
                    f_azar, k_estable = self._recambio()
                    if g is None:
                        nk.podar(t, r.semilla, r.BIN, r.POB, r.PRO, r.CRE, r.SIN, r.grado_e, r.grado_i,
                                 r.marca, f_azar, k_estable, self._syn_l, self.memoria is not None)
                    else:
                        g.podar(t, r.semilla, f_azar, k_estable)
            for reg in self.registros:
                reg.muestra()
        self.t_pared += time.perf_counter() - t0

    def _recambio(self):
        """Recambio al azar de la poda: (multiplicador de la probabilidad del genoma, protección por la fuerza).

        Durante el desarrollo, el del genoma (PREC_AZAR en cada poda) y sin protección.  En el adulto, una
        sinapsis que no se ha reforzado vive de media VIDA_DEBIL_S segundos del reloj lento (las inhibitorias,
        el doble), y reforzarla alarga su vida hasta exp(K_ESTABLE) veces: las fuertes se quedan y las
        débiles van y vienen."""
        if self.fase != 'adulto':
            return 1.0, 0.0
        p = min(0.5, self.compresion_lenta * self.cfg['T_PODAR'] * 1e-3 / VIDA_DEBIL_S)
        return p / PREC_AZAR, K_ESTABLE

    # ------------------------------------------------------------------ ensayo: reglas que callan y peso lento
    def activar_memoria(self, n_rafaga=3, banda_da=0.5, banda_na=0.5, tau_vuelta_s=600.0, tau_cons_s=60.0,
                        sueno=0.2, tau_permiso_s=0.0, k_permiso=1.0, banda_global=0.0, media_da_s=0.0, marca_s=0.0, coincidencia=False,
                        consigna=0.0, consigna_pobs='', consigna_marca_s=0.15, consigna_traza_s=0.6,
                        tau_cons_cb_s=0.0, tau_vuelta_cb_s=0.0, coac_cb=-1.0, bloque_cb=5.0, afloja_cb=0.0, homeo_oliva=1.0,
                        postura_cb=0,
                        sube_da=0.0, consigna_zona_ancho=0.0, consigna_zona_n=0,
                        explora=0.0, explora_s=5.0, explora_media_s=4.0, explora_paso=0.025, explora_espejo=0.9,
                        explora_mapa=0.0, explora_mapa_paso=0.025, explora_mapa_espejo=0.9):
        """ENSAYO (docs/ESTUDIO_APRENDIZAJE.md, propuestas P1 y P2).  Apagado, que es lo normal, no cambia nada.

        P1, que las reglas callen cuando no hay nada que aprender:
          n_rafaga   la regla hebbiana solo escribe si la neurona de destino ha disparado al menos esas
                     espigas en su ventana de 64 ms (1 = como siempre).
          banda_da   la regla de premio solo escribe con la parte de la señal de dopamina que se sale de esa
                     banda alrededor de lo esperado (0 = como siempre).
        P2, un peso lento que consolide: cada sinapsis plástica (hebbiana, de premio o del cerebelo) guarda
        un segundo valor.  El rápido, que es el que transmite, vuelve hacia él en tau_vuelta_s; él solo sigue
        al rápido, en tau_cons_s, mientras lo autoriza la dopamina fásica (fuera de banda_da), la
        noradrenalina fásica (por encima de 1 + banda_na veces su tono) o el sueño (con la fracción `sueno`).
        La protección frente al recambio lee el peso lento.  Los tiempos son de la red, no del cuerpo.
          banda_global   0: el permiso es de cada sitio (su dopamina y su noradrenalina).  Mayor que 0: el
                         permiso es uno para todo el cerebro y lo da solo la dopamina, cuando la media de su
                         señal en todos los sitios, suavizada 300 ms, se sale de esa banda.
          marca_s        > 0: la traza de la regla de premio tiene dos etapas.  La coincidencia deja una marca
                         que dura ese tiempo y que, al decaer, pasa a la traza que lee la dopamina; mientras la
                         dopamina está en fase la marca no pasa.  Así el premio solo consolida lo que ocurrió
                         antes de llegar él, y no lo que la corteza hace al notar el sabor.
          coincidencia   True: la traza de la regla de premio suma la coincidencia de las dos neuronas en
                         cualquiera de los dos órdenes, en vez de restar la inversa.  Con la traza de siempre, lo
                         que entra antes de una ráfaga y lo que entra después se cancelan, y el premio no sube el
                         peso medio de las entradas de la neurona que disparó antes de él.
          consigna       > 0: la dopamina escribe la consigna de las neuronas de `consigna_pobs` (patrones de
                         nombres de población separados por espacios), la tasa a la que su homeostasis las
                         lleva.  Sube la de las que dispararon de más en el medio segundo anterior al premio
                         (ver nucleo.consigna); el número es la velocidad de aprendizaje.  La marca dura
                         consigna_marca_s y la traza que lee la dopamina, consigna_traza_s.
          tau_cons_cb_s, tau_vuelta_cb_s   > 0: las sinapsis de la regla del cerebelo llevan sus dos velocidades propias
                         (Smith, Ghazizadeh y Shadmehr 2006): el peso lento sigue al rápido en tau_cons_cb_s, siempre
                         (la consolidación de la corteza del cerebelo a los núcleos no espera a un premio:
                         Kassardjian y cols. 2005; Shutoh y cols. 2006), y el rápido vuelve al lento en
                         tau_vuelta_cb_s.  Con 0, como las demás sinapsis.
          coac_cb        cuánto le enseña a cada músculo el error de su contrario.  -1, como siempre: lo mismo que el
                         propio y al revés, así que lo que gana uno lo pierde el otro, y tensar los dos a la vez no se puede
                         aprender.  0: a cada uno le enseña solo su error.  Más de 0: el error de cualquiera de los dos los
                         tensa a los dos, más al suyo (la regla en V con la que una persona aprende a sujetar lo que no es
                         estable: Franklin y cols. 2008).  En las microzonas de verdad, cuando los dos músculos se contraen a
                         la vez la mayoría de las Purkinje baja y casi todas las neuronas del núcleo suben (Frysinger y
                         cols. 1984; Wetts y cols. 1985).
          bloque_cb      solo es un error lo que la oliva de un músculo avisa en bloque: cuando pasa de tantas veces la
                         descarga de fondo.  Con la de fondo la contraria resta entera, como siempre, y no enseña nada.  Con 5,
                         mientras el maestro corrige avisa casi el 90 % del tiempo, y suelta, un 3 % (p134_avisos.py).
          afloja_cb      lo que sube cada fibra paralela en cada espiga suya, haya error o no, en espigas de trepadora: con
                         más de 0, el músculo que no se corrige se va aflojando.
          postura_cb     1: coac_cb y afloja_cb valen solo para lo que sostiene el cuerpo, que son el cuello y el tronco.  Las piernas y
                         los brazos siguen con la regla de siempre: para andar o alcanzar algo, los contrarios se turnan.  2: valen
                         también para las piernas, que cargan con el peso.  Pide un genoma con «pft», que da a cada uno sus fibras
                         paralelas; sin él, nada se afloja.
          homeo_oliva    por cuánto se multiplica en el adulto la homeostasis de las olivas de las microzonas.  Con 1, como
                         siempre, la oliva se acostumbra al error en un par de minutos, y cuando desaparece se queda
                         muda otro minuto y medio en el que se borra casi la mitad de lo aprendido (p132_oliva.py).  Con 0
                         avisa igual del primer error que del último.
          media_da_s     > 0: a la señal de dopamina que escribe se le resta su media de ese tiempo (el
                         premio esperado): un premio frecuente deja de empujar todos los pesos a la vez.
          tau_permiso_s  0: el permiso dura lo que la señal que lo da.  Mayor que 0: cada señal lo abre y
                         después se cierra con esa constante de tiempo (una ventana de consolidación, como en
                         el marcado y la captura sinápticos); k_permiso es cuánto lo abre una señal de 1 s.

        En la CPU y en la GPU.
        sube_da    > 0: la compuerta de la marca se cierra también mientras la dopamina sube (más que eso sobre su
                   valor de hace unos 300 ms).  El premio no acredita la reacción al propio premio.
        consigna_zona_ancho, consigna_zona_n   > 0: la consigna se reparte dentro de cada zona del mapa del cuerpo y no
                   entre toda la población.  La población lleva 2·n franjas de ese ancho (los n segmentos del mapa de
                   los flexores y después los n del de los extensores) y el resto (la cara): cada segmento, con su
                   flexor y su extensor, es una zona, y el resto otra.  Lo que aprende una parte del cuerpo no se lo
                   quita a las demás.
        explora    > 0: la corteza motora explora despacio (docs/ESTUDIO_APRENDIZAJE.md, apartado 24).  Cada zona del mapa del
                   cuerpo en `consigna_pobs` (las franjas de consigna_zona_ancho; un músculo cada una) recibe un empujón,
                   una corriente de ese tamaño que cambia poco a poco, en explora_s segundos: un cambio dura varias
                   zancadas y el premio puede juzgarlo.  La dopamina mueve el tono de la zona (una corriente propia, que se
                   queda) hacia lo que estaba explorando en los últimos explora_media_s segundos, a explora_paso por
                   unidad.  Aprenderlo como consigna de disparo no enseñaba nada frente a su control.  Como el empujón tiene
                   media cero, un premio sin relación con él no enseña nada.  La variabilidad motora lenta, que el cerebro
                   regula y que predice cuánto se aprende: Wu y cols. 2014; Dhawale, Smith y Ölveczky 2017.
                   explora_espejo es la parte del empujón común a los dos hemisferios (los movimientos en espejo del
                   recién nacido).  Sin aprendizaje o dormido, no explora.
        explora_mapa > 0: lo mismo con el mapa muscular de la corteza motora (las proyecciones que el genoma marca con
                   MAPA_M: del sentido de cada músculo a la salida de cada músculo del mismo miembro).  Cada una lleva una
                   fuerza, exp(aprendido + explora_mapa·x), con x un vaivén lento como el de arriba; la dopamina mueve lo
                   aprendido hacia lo que se exploraba.  Es lo que enseña a mandar según el momento del movimiento, que
                   con el tono de cada músculo no se puede (p101_sentido.py, p102_mapa.py).
        """
        r = self.red
        if self.gpu is not None:
            self.gpu.bajar(['syn_w'])
        self._memoria_desde = None
        self.memoria = dict(n_rafaga=int(n_rafaga), banda_da=float(banda_da), banda_na=float(banda_na),
                            tau_vuelta_s=float(tau_vuelta_s), tau_cons_s=float(tau_cons_s), sueno=float(sueno),
                            tau_permiso_s=float(tau_permiso_s), k_permiso=float(k_permiso), banda_global=float(banda_global), media_da_s=float(media_da_s),
                            marca_s=float(marca_s), coincidencia=bool(coincidencia), consigna=float(consigna),
                            consigna_pobs=str(consigna_pobs), consigna_marca_s=float(consigna_marca_s),
                            consigna_traza_s=float(consigna_traza_s), tau_cons_cb_s=float(tau_cons_cb_s),
                            tau_vuelta_cb_s=float(tau_vuelta_cb_s), coac_cb=float(coac_cb), bloque_cb=float(bloque_cb),
                            afloja_cb=float(afloja_cb), homeo_oliva=float(homeo_oliva), postura_cb=int(postura_cb), sube_da=float(sube_da),
                            consigna_zona_ancho=float(consigna_zona_ancho), consigna_zona_n=int(consigna_zona_n),
                            explora=float(explora), explora_s=float(explora_s), explora_media_s=float(explora_media_s),
                            explora_paso=float(explora_paso), explora_espejo=float(explora_espejo),
                            explora_mapa=float(explora_mapa), explora_mapa_paso=float(explora_mapa_paso),
                            explora_mapa_espejo=float(explora_mapa_espejo))
        self._ventana = np.zeros(self.q.NC)
        if self._syn_l.shape != r.syn_w.shape:
            self._syn_l = r.syn_w.copy()
        regla = r.pr_regla
        self._lista_pl = np.nonzero((regla == nk.R_STDP) | (regla == nk.R_DA_D1) | (regla == nk.R_DA_D2)
                                    | (regla == nk.R_CEREBELO))[0].astype(np.int32)
        self._pr_kc = np.zeros(r.n_proy, np.float32)
        self._pr_kv = np.zeros(r.n_proy, np.float32)
        self._lista_cb = np.nonzero(regla == nk.R_CEREBELO)[0]
        self.q.banda_da = float(banda_da)
        self.q.banda_na = float(banda_na)
        self.q.banda_global = float(banda_global)
        self.q.tau_media_da = 1000.0 * float(media_da_s)
        self.q.sube_da = float(sube_da)
        self._k_cons = float(consigna)
        self._activar_explora()
        self._activar_mapa()
        if self._cons_viva:
            self._cons_pobs = np.zeros(r.n_pop, bool)
            for patron in consigna_pobs.split():
                for nom in r.buscar(patron):
                    self._cons_pobs[r.idx[nom]] = True
            self._cons_grupos = []                       # los grupos de neuronas entre los que se reparte la consigna
            za, zn = float(consigna_zona_ancho), int(consigna_zona_n)
            for p in np.nonzero(self._cons_pobs)[0]:
                a, b = int(r.pop_ini[p]), int(r.pop_ini[p + 1])
                if b <= a:
                    continue
                if za > 0.0 and zn > 0:
                    u = (np.arange(b - a) + 0.5) / (b - a)
                    zona = np.where(u < 2 * zn * za, np.floor(u / za).astype(np.int64) % zn, zn)
                    self._cons_grupos.extend(a + np.nonzero(zona == z)[0] for z in range(zn + 1) if (zona == z).any())
                else:
                    self._cons_grupos.append(np.arange(a, b))
            self._cons_dec = (math.exp(-self.cfg['T_CONS'] / (1000.0 * float(consigna_marca_s))),
                              math.exp(-self.cfg['T_CONS'] / (1000.0 * float(consigna_traza_s))))
            self._cons_z = np.zeros((2, r.n_din), np.float32)
            self.al_dia('cuenta')
            self._cons_prev = r.cuenta[:r.n_din].copy()
            if self.gpu is not None:
                self.gpu.activar_consigna(self._cons, self._cons_prev, self._cons_z)
        self._s_ld = 1.0 if coincidencia else -1.0
        if self.gpu is not None:
            self.gpu.s_ld = self._s_ld
        self._lista_cov = np.nonzero((regla == nk.R_DA_D1) | (regla == nk.R_DA_D2))[0] if coincidencia else None
        self._umbral()
        self._activar_microzonas()
        if marca_s > 0.0:
            self._dec1 = math.exp(-self.cfg['T_CONS'] / (1000.0 * float(marca_s)))
            if self._syn_e2.shape != r.syn_e.shape:
                self._syn_e2 = np.zeros_like(r.syn_e)
            if self.gpu is not None:
                self.gpu.activar_marca(self._dec1)
        self.q.permiso = np.zeros(self.q.NC)
        self.q.permiso_n = 0
        if self.gpu is not None:
            self.gpu.activar_memoria(int(n_rafaga), self._lista_pl, self._syn_l)

    def _memoria_del_genoma(self):
        """El genoma que aprende vive de adulto con las reglas que callan, el peso lento y la consigna aprendida
        (genoma/aprendizaje.py, MEMORIA)."""
        if getattr(self.red.genoma, 'aprende', False):
            from .genoma.aprendizaje import MEMORIA
            self.activar_memoria(**MEMORIA)
            self._memoria_desde = self.t

    def _memoria_sin_usar(self):
        """True si la memoria es la del genoma y todavía no ha escrito nada: el cerebro recién madurado se guarda sin
        ella, y quien lo cargue la enciende con los valores que tenga entonces el genoma."""
        return (self._memoria_desde == self.t and np.array_equal(self.peso_lento, self.red.syn_w)
                and bool((self.consigna == 1.0).all()))

    @property
    def peso_lento(self):
        """El peso lento de cada sinapsis (misma disposición que red.syn_w); None sin activar_memoria."""
        if self.memoria and self.gpu is not None:
            self.gpu.bajar_lento(self._syn_l)
        return self._syn_l if self.memoria else None

    @property
    def consigna(self):
        """La consigna de cada neurona (1 = la tasa de su población), al día."""
        if self._cons_viva and self.gpu is not None:
            self.gpu.bajar_consigna(self._cons)
        return self._cons

    def _consigna_reparto(self):
        """La consigna media de cada población (o de cada zona del mapa del cuerpo, con consigna_zona_n) se queda en 1:
        el premio cambia cómo se reparte la actividad entre sus neuronas, no cuánta hay.  Sin esto, cada premio sube un poco la de todas (todas disparan algo
        más antes de un movimiento) y al cabo de horas la población entera estaría en el tope."""
        r = self.red
        cons = self.consigna
        for g in self._cons_grupos:
            cons[g] *= np.float32(math.exp(-float(np.log(cons[g].astype(np.float64)).mean())))
        np.clip(cons, nk.CONS_MIN, nk.CONS_MAX, out=cons)
        if self.gpu is not None:
            self.gpu.subir_consigna(cons)

    # ------------------------------------------------------------------ exploración lenta de la corteza motora
    def _mensaje(self, comp):
        """La dopamina fásica que enseña a lo que se explora: solo las subidas, y con saturación.  Tras cada gota la dopamina
        cae por debajo de su referencia y esa bajada borraba parte de lo recién escrito (estudio, apartado 24; p104_mensaje.py)."""
        d = np.maximum(self.q.d_fasica[comp], 0.0)
        return d / (d + 0.5)

    TONO_MAX = 3.0                                   # tope del tono de una zona, en unidades de `explora`

    def _activar_explora(self):
        """Zonas, empujones y marcas de la exploración (ver activar_memoria, explora)."""
        m, r = self.memoria, self.red
        self._explora_quitar()
        antes, self._expl = self._expl, None
        self._cons_viva = m['consigna'] > 0.0
        if m['explora'] <= 0.0:
            return
        ancho = m['consigna_zona_ancho'] or 0.035
        grupos, zona, comp = [], [], []
        for patron in m['consigna_pobs'].split():
            for nom in r.buscar(patron):
                p = r.idx[nom]
                a, b = int(r.pop_ini[p]), int(r.pop_ini[p + 1])
                z = np.floor((np.arange(b - a) + 0.5) / (b - a) / ancho + 1e-9).astype(np.int64)
                for k in np.unique(z):
                    grupos.append(a + np.nonzero(z == k)[0])
                    zona.append(int(k))
                    comp.append(int(self.q.comp_de_pob[p]))
        n = len(grupos)
        self._expl = dict(grupos=grupos, zona=np.array(zona), comp=np.array(comp), n_z=max(zona) + 1,
                          x=np.zeros(n), media=np.zeros(n), tono=np.zeros(n), puesto=np.zeros(n, np.float32),
                          tramos=[(int(g[0]), int(g[-1]) + 1) for g in grupos])
        if antes is not None and antes['tono'].size == n:
            self._expl['tono'] = antes['tono']

    def _explora_poner(self, I):
        """Lleva la corriente de cada zona a I (quitando la que había)."""
        e, r = self._expl, self.red
        I = np.asarray(I, np.float32)
        for g, d in zip(e['grupos'], I - e['puesto']):
            r.ibias[g] += d
        e['puesto'] = I
        if self.gpu is not None:
            self.gpu.subir_tramos('ibias', e['tramos'])

    def _explora_quitar(self):
        if self._expl is not None and self._expl['puesto'].any():
            self._explora_poner(np.zeros(len(self._expl['grupos'])))

    def _explora_marca(self, T):
        e, m, q = self._expl, self.memoria, self.q
        s = max(0.0, min(1.0, float(self.sueno.vigilia)))      # lo que de verdad empuja (_explora_paso): dormido, nada
        e['media'] += T / (1000.0 * m['explora_media_s']) * (s * e['x'] - e['media'])
        if self.aprendizaje and q.d_fasica is not None:
            # escribe la dopamina fásica tal cual.  La media que se resta para las sinapsis (media_da_s) es aquí solo
            # ruido: entre premio y premio escribía tanto como los premios (estudio, apartado 24)
            e['tono'] += m['explora_paso'] * self._mensaje(e['comp']) * e['media']
            np.clip(e['tono'], -self.TONO_MAX, self.TONO_MAX, out=e['tono'])

    def _explora_paso(self, T):
        e, m, r = self._expl, self.memoria, self.red
        if not self.aprendizaje:
            e['x'][:] = 0.0
            self._explora_poner(m['explora'] * e['tono'])
            return
        rng = np.random.default_rng((int(r.semilla) & 0xFFFFFFFF, int(self.t // T)))     # sin estado: se repite igual al recargar
        comun, propio = rng.standard_normal(e['n_z'])[e['zona']], rng.standard_normal(e['x'].size)
        k, c = math.exp(-T / (1000.0 * m['explora_s'])), m['explora_espejo']
        e['x'] = k * e['x'] + math.sqrt(1.0 - k * k) * (math.sqrt(c) * comun + math.sqrt(1.0 - c) * propio)
        self._explora_poner(m['explora'] * np.clip(e['tono'] + max(0.0, min(1.0, float(self.sueno.vigilia))) * e['x'], -self.TONO_MAX, self.TONO_MAX))

    # ------------------------------------------------------------------ exploración lenta del mapa muscular
    MAPA_MIN, MAPA_MAX = -3.0, 2.0                   # tope de lo aprendido más lo explorado (logaritmo de la fuerza)

    def _activar_mapa(self):
        m, r = self.memoria, self.red
        antes, self._mapa = self._mapa, None
        if antes is not None:
            r.pr_gan[antes['proy']] = 1.0
        if m['explora_mapa'] <= 0.0:
            return
        from .genoma.aprendizaje import MAPA_M
        proy = [q for q, pr in enumerate(r.proys) if (pr.via or '').startswith(MAPA_M)]
        if not proy:
            return
        via = [r.proys[q].via for q in proy]
        claves = {v: i for i, v in enumerate(dict.fromkeys(via))}       # la misma conexión en los dos hemisferios
        n = len(proy)
        self._mapa = dict(proy=np.array(proy), via=via, clave=np.array([claves[v] for v in via]), n_c=len(claves),
                          comp=np.array([int(self.q.comp_de_pob[r.pr_dst[q]]) for q in proy]),
                          x=np.zeros(n), media=np.zeros(n), w=np.zeros(n))
        if antes is not None and antes['w'].size == n:
            self._mapa['w'] = antes['w']
        self._mapa_poner(0.0)

    def _mapa_poner(self, s):
        e = self._mapa
        self.red.pr_gan[e['proy']] = np.exp(np.clip(e['w'] + s * e['x'], self.MAPA_MIN, self.MAPA_MAX))

    def _mapa_marca(self, T):
        e, m, q = self._mapa, self.memoria, self.q
        s = m['explora_mapa'] * max(0.0, min(1.0, float(self.sueno.vigilia)))
        e['media'] += T / (1000.0 * m['explora_media_s']) * (s * e['x'] - e['media'])
        if self.aprendizaje and q.d_fasica is not None:
            e['w'] += m['explora_mapa_paso'] * self._mensaje(e['comp']) * e['media']
            np.clip(e['w'], self.MAPA_MIN, self.MAPA_MAX, out=e['w'])

    def _mapa_paso(self, T):
        e, m = self._mapa, self.memoria
        if not self.aprendizaje:
            e['x'][:] = 0.0
            self._mapa_poner(0.0)
            return
        rng = np.random.default_rng((int(self.red.semilla) & 0xFFFFFFFF, int(self.t // T), 1))
        comun, propio = rng.standard_normal(e['n_c'])[e['clave']], rng.standard_normal(e['x'].size)
        k, c = math.exp(-T / (1000.0 * m['explora_s'])), m['explora_mapa_espejo']
        e['x'] = k * e['x'] + math.sqrt(1.0 - k * k) * (math.sqrt(c) * comun + math.sqrt(1.0 - c) * propio)
        self._mapa_poner(m['explora_mapa'] * max(0.0, min(1.0, float(self.sueno.vigilia))))

    def _consigna_paso(self, T):
        r, q = self.red, self.q
        if q.d_escribe is None or q.fase_da is None:
            return
        d = q.d_escribe[q.comp_de_pob]
        f = np.where(self._cons_pobs, self._k_cons * d, 0.0).astype(np.float32)
        if not self.aprendizaje:
            f[:] = 0.0
        puerta = np.where(self._cons_pobs, q.fase_da[q.comp_de_pob].astype(np.float32), -1.0).astype(np.float32)
        if self.gpu is not None:
            self.gpu.consigna(T, self._cons_dec[0], self._cons_dec[1], f, puerta)
        else:
            nk.consigna(r.n_fuente, r.n_din, float(T), self._cons_dec[0], self._cons_dec[1], r.pop_de, f, puerta,
                        r.cuenta, self._cons_prev, r.tasa, self._cons_z[0], self._cons_z[1], self._cons)

    def _umbral(self):
        """Umbral de la coincidencia sin signo: lo que una llegada suma de media a la traza de premio cuando la
        neurona de destino dispara a la tasa media de su población.  Se pone al día cada 10 s."""
        r = self.red
        if self._lista_cov is None or not self._lista_cov.size:
            return
        self.al_dia('tasa')
        lp, ld = r.LUT[0], r.LUT[1]
        S = float(sum(lp[b, 1 << k] + ld[b, 1 << k] for b in range(8) for k in range(8)))
        for p in self._lista_cov:
            d = r.pr_dst[p]
            i0 = r.pop_ini[d]
            r.PRO[13][p] = S * float(r.tasa[i0:i0 + r.pop_n[d]].mean()) * 1e-3
        if self.gpu is not None:
            self.gpu.subir_umbral()

    def _activar_microzonas(self):
        """Lo que la memoria cambia en las microzonas del cerebelo con la regla de signo (activar_memoria: coac_cb, bloque_cb,
        afloja_cb y homeo_oliva)."""
        r, m = self.red, self.memoria
        self._olivas = None
        contra = [q for q, pr in enumerate(r.proys) if pr.canal == 'contraria']
        if not contra:
            return
        sostienen = ('cuello_', 'tronco_') + (('cadera_', 'rodilla_', 'tobillo_', 'dedos_pie_') if m['postura_cb'] == 2 else ())

        def tensa(q):
            """¿A todos los músculos de esta proyección les vale la regla que tensa?"""
            suyos, (a, b) = r.pobs[int(r.pr_dst[q])].grupos, r.proys[q].d
            return not m['postura_cb'] or all(x.startswith(sostienen) for x in suyos[round(a * len(suyos)):round(b * len(suyos))])
        alfa = r.PRO[13]
        alfa[contra] = -1.0
        for q in (q for q, pr in enumerate(r.proys) if pr.regla == 'cerebelo_signo'):
            alfa[q] = -m['afloja_cb'] if tensa(q) else 0.0
        pobs = sorted({int(r.pr_src[q]) for q in contra})
        for p in pobs:
            r.pp_hf[p] = m['homeo_oliva'] * r.pobs[p].homeostasis
        if m['coac_cb'] > -1.0:
            grupos = [len(r.pobs[p].grupos) for p in pobs]             # cada grupo es la oliva de un músculo
            primero = dict(zip(pobs, np.cumsum([0] + grupos)))
            tramos = [(int(r.pop_ini[p]), int(r.pop_ini[p + 1])) for p in pobs]
            self.al_dia('cuenta')
            o = self._olivas = dict(
                contra=contra, tramos=tramos, grupos=grupos, b=np.where([tensa(q) for q in contra], round(m['coac_cb'] * nk.UNO_ENS) / nk.UNO_ENS, -1.0),
                de=np.array([primero[int(r.pr_src[q])] + round(r.proys[q].o[0] * len(r.pobs[r.pr_src[q]].grupos)) for q in contra]),
                hz_por=np.concatenate([np.full(g, 1000.0 / CICLO * g / (b - a)) for (a, b), g in zip(tramos, grupos)]))
            o.update(n=self._espigas_olivas(), hz=np.ones(sum(grupos)), fondo=1.0, bloque=np.zeros(sum(grupos), bool))
        if self.gpu is not None:
            self.gpu.subir_umbral()

    def _espigas_olivas(self):
        o = self._olivas
        return np.concatenate([self.red.cuenta[a:b].reshape(g, -1).sum(1) for (a, b), g in zip(o['tramos'], o['grupos'])])

    def _microzonas_paso(self):
        """Con coac_cb mayor que -1, mira en cada ciclo qué olivas disparan en bloque: es lo que hacen cuando avisan de un error, y es
        lo que distingue el aviso de su descarga de fondo, que va suelta.  Mientras dura, lo que esa oliva le dice al músculo contrario
        es también que se tense; el resto del tiempo, lo de siempre, y así la descarga de fondo de las dos se anula y no enseña nada."""
        o, m = self._olivas, self.memoria
        if self.gpu is not None:
            self.gpu.bajar_cuentas(o['tramos'])
        n = self._espigas_olivas()
        o['hz'] += (1.0 - math.exp(-CICLO / nk.TAU_ENS)) * ((n - o['n']) * o['hz_por'] - o['hz'])
        o['n'] = n
        o['fondo'] += CICLO / 10000.0 * (float(np.median(o['hz'])) - o['fondo'])     # la mediana de los músculos, en 10 s: corregir, corrigen pocos
        self._avisan(o['hz'] > m['bloque_cb'] * max(o['fondo'], 0.5))

    def _avisan(self, bloque):
        """Qué olivas avisan de un error: las suyas son las contrarias que ponen coac_cb en vez de -1."""
        o = self._olivas
        if (bloque != o['bloque']).any():
            o['bloque'] = bloque
            self.red.PRO[13][o['contra']] = np.where(bloque[o['de']], o['b'], -1.0)
            if self.gpu is not None:
                self.gpu.subir_umbral()

    def _asentar(self):
        r, q, m = self.red, self.q, self.memoria
        if self.t % (10 * T_LENTO) == 0:
            self._umbral()
        per = q.permiso / max(1, q.permiso_n)
        q.permiso[:] = 0.0
        q.permiso_n = 0
        if not self.aprendizaje:                     # parado: ningún peso se mueve, y la ventana abierta se va cerrando
            if m['tau_permiso_s'] > 0.0:
                self._ventana *= math.exp(-T_LENTO * 1e-3 / m['tau_permiso_s'])
            return
        if m['tau_permiso_s'] > 0.0:
            self._ventana *= math.exp(-T_LENTO * 1e-3 / m['tau_permiso_s'])
            self._ventana += m['k_permiso'] * per
            np.minimum(self._ventana, 1.0, out=self._ventana)
            per = self._ventana.copy()
        if self.sueno.vigilia < 0.5:
            np.maximum(per, m['sueno'], out=per)
        self.permiso = per
        kc = 1.0 - math.exp(-T_LENTO * 1e-3 / m['tau_cons_s'])
        self._pr_kc[:] = kc * per[q.comp_dst]
        self._pr_kv[:] = 1.0 - math.exp(-T_LENTO * 1e-3 / m['tau_vuelta_s'])
        # el cerebelo, con dos velocidades propias (ver activar_memoria): su peso lento sigue al rápido siempre,
        # sin esperar al permiso, y el rápido vuelve al lento antes de que lo borre la recuperación espontánea
        if m.get('tau_cons_cb_s', 0.0) > 0.0:
            self._pr_kc[self._lista_cb] = 1.0 - math.exp(-T_LENTO * 1e-3 / m['tau_cons_cb_s'])
        if m.get('tau_vuelta_cb_s', 0.0) > 0.0:
            self._pr_kv[self._lista_cb] = 1.0 - math.exp(-T_LENTO * 1e-3 / m['tau_vuelta_cb_s'])
        if self.gpu is not None:
            self.gpu.asentar(self._pr_kv, self._pr_kc)
        else:
            nk.asentar(self._lista_pl, self._pr_kv, self._pr_kc, r.pop_n, r.PRO, r.SIN, self._syn_l)

    def _homeostasis(self, T):
        r, cfg = self.red, self.cfg
        f_sube, f_baja = self.sueno.compuertas()
        if self.gpu is not None:
            self.gpu.homeostasis(T, cfg['alfa'], cfg['eta_e'], cfg['eta_i'], f_sube, f_baja)
        else:
            nk.homeostasis(r.n_fuente, r.n_din, float(T), float(cfg['alfa']), float(cfg['eta_e']),
                           float(cfg['eta_i']), float(f_sube), float(f_baja), r.pop_de, r.pp_obj, r.pp_hmodo,
                           r.pp_hf if self.fase == 'adulto' else r.pp_hf1, r.cuenta, r.cuenta_prev,
                           r.tasa, r.esc, r.ibias, r.muerta, self._cons)
        if r.n_pop_gr:
            cu = r.pop_cuenta[r.n_pop_din:]
            tasa = (cu - self._gr_prev) / (self._gr_n * T * 1e-3)
            self._gr_prev = cu.copy()
            self._gr_tasa += cfg['alfa'] * (tasa - self._gr_tasa)
            if cfg['eta_gr'] > 0:
                err = np.clip((self._gr_obj - self._gr_tasa) / self._gr_obj, -3.0, 1.0)
                err[self._golgi > 0.0] = 0.0                    # esas las lleva el freno de Golgi
                r.gr_esc[:] = np.clip(r.gr_esc * np.exp(cfg['eta_gr'] * err), 0.05, 20.0)

    golgi_tau_ms = 0.0          # memoria del freno de Golgi.  Con 30 ms el lazo oscilaba a unos 10 Hz (p115_sincronia.py)

    def _golgi_paso(self, T):
        """La inhibición de Golgi sobre las granulosas, por capa: sube cuando disparan de más y baja cuando de menos, y así
        la parte de las fibras paralelas activas no depende de cuánta entrada haya (Marr 1969; Albus 1971)."""
        r = self.red
        cu = r.pop_cuenta[r.n_pop_din:]
        tasa = (cu - self._golgi_prev) / (self._gr_n * T * 1e-3)
        self._golgi_prev = cu.copy()
        if self._golgi_tasa is None:
            self._golgi_tasa = tasa
        k = 1.0 - math.exp(-T / self.golgi_tau_ms) if self.golgi_tau_ms > 0.0 else 1.0
        self._golgi_tasa = self._golgi_tasa + k * (tasa - self._golgi_tasa)
        err = np.clip((self._gr_obj - self._golgi_tasa) / self._gr_obj, -3.0, 1.0)
        r.gr_esc[:] = np.clip(r.gr_esc * np.exp(self._golgi * err), 0.05, 20.0)

    def medir(self, ms):
        """Avanza `ms` y devuelve la actividad media de ese tramo."""
        r = self.red
        self.al_dia('cuenta')
        c0 = r.cuenta.copy()
        p0 = r.pop_cuenta.copy()
        a0, n0 = self.q.acum.copy(), self.q.n_acum
        self.avanzar(ms)
        self.al_dia('cuenta')
        C = (self.q.acum - a0) / max(1, self.q.n_acum - n0)
        return Medida(self, ms, r.cuenta - c0, r.pop_cuenta - p0, C)

    # ================================================================== fases
    def desarrollar(self, segundos, informe=5.0, ambiente=True, sobre_hasta=0.65, plast=3.0):
        """Fase de desarrollo: la red parte sin sinapsis y se cablea sola.

        * sinaptogénesis con sobreproducción hasta `sobre_hasta` (fracción del tiempo);
        * después, poda del exceso (las sinapsis débiles caen primero);
        * plasticidad y homeostasis aceleradas; el ruido espontáneo decae."""
        self.fase = 'desarrollo'
        self.estructural = True
        self.q.plast = plast
        self._cfg_viva = None
        cfg = self.cfg
        cfg.update(eta_e=0.05, eta_i=0.3, eta_gr=0.15, T_CRECER=200)
        total = int(segundos * 1000)
        t_ini = self.t
        prox = informe * 1000
        while self.t - t_ini < total:
            f = (self.t - t_ini) / total
            self.red.fijar_sobreproduccion(1.0 if f < sobre_hasta else
                                           max(0.0, 1.0 - (f - sobre_hasta) / (0.9 - sobre_hasta)))
            self.ruido_f = 1.0 - 0.5 * min(1.0, f / 0.8)
            if ambiente:
                self.ambiente_aleatorio()
            self.avanzar(300 if total - (self.t - t_ini) >= 300 else total - (self.t - t_ini))
            if self.t - t_ini >= prox or self.t - t_ini >= total:
                prox += informe * 1000
                self.historia.append(self.instantanea())
                if self.verbose:
                    print(self.linea_estado(), flush=True)
        self.reposo()

    def madurar(self, reposo_s=12.0):
        """Paso a la fase adulta.

        Primero un tramo en reposo (entradas a su tasa basal) con la química en
        su nivel tónico y la homeostasis todavía rápida, para que cada población
        encuentre su punto de trabajo sin estimulación; al final se toma como
        referencia tónica de cada núcleo modulador su tasa de reposo (corrección
        pequeña).  Después: plasticidad basal, homeostasis lenta y recambio
        sináptico lento; con el genoma que aprende, también su memoria."""
        self.reposo()
        self._cfg_viva = None
        self.q.plast = 1.0
        self.red.fijar_sobreproduccion(0.0)
        self.ruido_f = 0.5
        self.q.a_tonico()
        if reposo_s > 0:
            r = self.red
            self.cfg.update(eta_e=0.08, eta_i=0.6, eta_gr=0.2)
            self.avanzar(int(reposo_s * 500))
            self.cfg.update(eta_e=0.04, eta_i=0.3, eta_gr=0.1)
            p0 = r.pop_cuenta.copy()
            dur = int(reposo_s * 500)
            self.avanzar(dur)
            self.q.calibrar((r.pop_cuenta - p0) / (np.maximum(r.pop_n, 1) * dur * 1e-3))
        self.fase = 'adulto'
        self.cfg.update(eta_e=0.005, eta_i=0.02, eta_gr=0.02, T_CRECER=1000)
        if not self.memoria:
            self._memoria_del_genoma()

    def congelar(self, estructura=True, aprendizaje=False, homeostasis=True):
        """Para experimentos controlados: detiene el cableado, el aprendizaje o la homeostasis.

        Con el aprendizaje parado no cambia ningún peso, tampoco el lento, ni la consigna.  Es una intervención, no
        parte del cerebro: un estado guardado congelado vuelve vivo, y congelar(False, False, False) lo despierta."""
        self.estructural = not estructura
        self.aprendizaje = not aprendizaje
        if homeostasis:
            if self._cfg_viva is None:
                self._cfg_viva = {k: self.cfg[k] for k in ETAS}
            self.cfg.update(eta_e=0.0, eta_i=0.0, eta_gr=0.0)
        elif self._cfg_viva is not None:
            self.cfg.update(self._cfg_viva)
            self._cfg_viva = None

    # ================================================================== intervenciones
    def farmaco(self, nombre, dosis=1.0):
        return self.q.farmaco(nombre, dosis)

    def retirar_farmacos(self):
        self.q.retirar_farmacos()

    def lesionar(self, patron, fraccion=1.0):
        """Destruye una fracción de las neuronas de las poblaciones que casan."""
        r = self.red
        self.al_dia('muerta', 'esc', 'ibias')
        total = 0
        for i in self.ids(patron):
            a, b = r.rango(r.nombres[i])
            n = int(round((b - a) * fraccion))
            sel = a + self._rng.permutation(b - a)[:n]
            if r.pop_modo[i] == nk.M_FUENTE:
                r.tasa_ent[sel] = 0.0
                r.tasa_base[sel] = 0.0
            elif r.pop_modo[i] == nk.M_DIN:
                r.muerta[sel] = 1
                r.esc[sel] = 0.0
                r.ibias[sel] = -100.0
            else:
                raise ValueError('las granulosas por eventos no admiten lesión individual')
            total += n
        self.a_la_tarjeta('muerta', 'esc', 'ibias')
        return total

    # ================================================================== lecturas
    def sinapsis(self):
        """Número de sinapsis existentes: total y por división del destino."""
        r = self.red
        out = {'total': int(r.pr_nsin.sum())}
        for q, pr in enumerate(r.proys):
            d = r.genoma.pobs[pr.destino].division
            out[d] = out.get(d, 0) + int(r.pr_nsin[q])
        return out

    def _estadistica_pesos(self):
        """Suma de pesos y número de sinapsis de cada proyección."""
        if self.gpu is not None:
            return self.gpu.pesos()
        r = self.red
        suma = np.zeros(r.n_proy)
        cuenta = np.zeros(r.n_proy, np.int64)
        nk.estadistica_pesos(r.pop_n, r.PRO, r.SIN, suma, cuenta)
        return suma, cuenta

    def pesos(self):
        """Peso medio relativo (w / w_max) y número de sinapsis por regla de plasticidad."""
        r = self.red
        suma, cuenta = self._estadistica_pesos()
        self._suma_w, self._cuenta_w = suma, cuenta
        nombres = {nk.R_FIJA: 'fija', nk.R_STDP: 'stdp', nk.R_DA_D1: 'dopamina_D1',
                   nk.R_DA_D2: 'dopamina_D2', nk.R_CEREBELO: 'cerebelo', nk.R_INH: 'inhibitoria'}
        out = {}
        for regla, nom in nombres.items():
            m = (r.pr_regla == regla) & (cuenta > 0)
            if m.any():
                out[nom] = dict(sinapsis=int(cuenta[m].sum()),
                                w_rel=float((suma[m] / r.pr_wmax[m]).sum() / cuenta[m].sum()))
        return out

    def peso_medio(self, origen, destino):
        """Peso medio relativo (w / w_max) de las proyecciones origen -> destino (patrones)."""
        r = self.red
        suma, cuenta = self._estadistica_pesos()
        m = np.isin(r.pr_src, self.ids(origen)) & np.isin(r.pr_dst, self.ids(destino)) & (cuenta > 0)
        if not m.any():
            return float('nan'), 0
        return float((suma[m] / r.pr_wmax[m]).sum() / cuenta[m].sum()), int(cuenta[m].sum())

    def sinapsis_de(self, origen, destino, grupo=None, regla=None):
        """Sinapsis existentes de las proyecciones origen -> destino (patrones).

        grupo: restringe las neuronas de origen a uno o varios de sus grupos
        (nombre o lista de nombres), p. ej. los glomérulos de un olor.
        regla: solo las vías con esa regla de plasticidad ('stdp', 'da_d1',
        'da_d2', 'cerebelo', 'inh', 'fija').
        Devuelve (w, e): el peso relativo (w / w_max) de cada sinapsis y su
        traza de elegibilidad (None si la regla de la vía no la usa).  Con el
        cableado congelado el orden de las sinapsis no cambia, así que dos
        lecturas sucesivas se pueden restar sinapsis a sinapsis."""
        r = self.red
        self.al_dia('syn_cnt', 'syn_w', 'syn_e')
        ws, es = [], []
        m = np.isin(r.pr_src, self.ids(origen)) & np.isin(r.pr_dst, self.ids(destino))
        if regla is not None:
            m &= r.pr_regla == {'fija': nk.R_FIJA, 'stdp': nk.R_STDP, 'da_d1': nk.R_DA_D1, 'da_d2': nk.R_DA_D2,
                                'cerebelo': nk.R_CEREBELO, 'inh': nk.R_INH}[regla]
        for q in np.nonzero(m)[0]:
            S = int(r.pr_src[q])
            if grupo is None:
                tramos = [(0, int(r.pop_n[S]))]
            else:
                gs = [grupo] if isinstance(grupo, str) else list(grupo)
                tramos = [(a, b) for g, a, b in r.grupos.get(r.nombres[S], []) if g in gs]
            K, off, coff, eoff = int(r.pr_K[q]), int(r.pr_off[q]), int(r.pr_coff[q]), int(r.pr_eoff[q])
            for a, b in tramos:
                cnt = r.syn_cnt[coff + a:coff + b].astype(np.int64)
                n = int(cnt.sum())
                if n == 0:
                    continue
                s = np.repeat(np.arange(a, b, dtype=np.int64), cnt)
                k = np.arange(n, dtype=np.int64) - np.repeat(np.cumsum(cnt) - cnt, cnt)
                ws.append(r.syn_w[off + s * K + k] / r.pr_wmax[q])
                if eoff >= 0:
                    es.append(r.syn_e[eoff + s * K + k])
        w = np.concatenate(ws) if ws else np.zeros(0, np.float32)
        e = np.concatenate(es) if es and len(es) == len(ws) else None
        return w, e

    def tasas_recientes(self):
        """Tasa media reciente (media móvil de la homeostasis) por sistema, en Hz."""
        r = self.red
        self.al_dia('tasa')
        out = {}
        for nom, pat in SISTEMAS:
            ids = self.ids(pat)
            s = n = 0.0
            for i in ids:
                if r.pop_modo[i] == nk.M_EVENTOS:
                    s += self._gr_tasa[i - r.n_pop_din] * r.pop_n[i]
                else:
                    a, b = int(r.pop_ini[i]), int(r.pop_ini[i + 1])
                    s += float(r.tasa[a:b].sum())
                n += r.pop_n[i]
            out[nom] = s / max(1.0, n)
        return out

    def instantanea(self):
        r = self.red
        self.al_dia('tasa', 'esc')
        vivos = slice(r.n_fuente, r.n_din)
        return dict(t=self.t / 1000.0, fase=self.fase, sinapsis=self.sinapsis(),
                    objetivo=int(r.pr_obj.sum()), tasas=self.tasas_recientes(),
                    esc_mediana=float(np.median(r.esc[vivos])), niveles=self.q.niveles(),
                    desbordes=int(self.desbordes), t_pared=self.t_pared)

    def linea_estado(self):
        s = self.instantanea()
        ta = s['tasas']
        return (f"t={s['t']:7.1f} s | sinapsis {s['sinapsis']['total'] / 1e6:8.3f} M "
                f"({100.0 * s['sinapsis']['total'] / max(1, s['objetivo']):5.1f} % del objetivo) | "
                f"Hz: pir {ta['corteza · piramidales']:.2f}, int {ta['corteza · interneuronas']:.2f}, "
                f"tal {ta['tálamo · relevo']:.2f}, MSN {ta['estriado · vía directa (D1)']:.2f}, "
                f"DA {ta['dopamina (SNc/ATV)']:.2f}, Purk {ta['cerebelo · Purkinje']:.1f}, "
                f"gran {ta['cerebelo · granulosas']:.2f}, moto {ta['salida · motoneuronas']:.2f} | "
                f"esc {s['esc_mediana']:.2f} | {self.t_pared:6.1f} s reales")

    def leer_salidas(self, ms=500):
        """Avanza `ms` y devuelve la tasa (Hz) de cada grupo de neuronas de salida."""
        m = self.medir(ms)
        r = self.red
        out = {}
        for i, p in enumerate(r.pobs):
            if p.rol != 'salida':
                continue
            if p.nombre in r.grupos:
                for g, hz in m.grupos(p.nombre).items():
                    out[f'{p.nombre}:{g}'] = hz
            else:
                out[p.nombre] = float(m.hz_pob[i])
        return out

    # ================================================================== persistencia
    OPCIONALES = ('syn_l.npy', 'consigna.npy', 'tono_motor.npy', 'mapa_muscular.npy')   # los que no lleva todo estado

    def guardar(self, carpeta, otros=None):
        """Guarda el cerebro entero, con todo lo que hace falta para seguir justo donde estaba.  Se escribe aparte y se
        cambia de una vez (guardado.py): si el proceso muere a medias queda el estado anterior.

        No se guardan las intervenciones del experimento: corrientes externas, fármacos, aportes de sustancias, presión
        de sueño fijada ni lo congelado (`congelar`).
        otros: {archivo: función(ruta)}, lo que añade a la carpeta quien lleva el cerebro (Cuerpo.guardar)."""
        def escribir(prov):
            self._escribir(prov)
            for nombre, f in (otros or {}).items():
                f(os.path.join(prov, nombre))
        guardado.guardar(carpeta, escribir, self.OPCIONALES)

    def _escribir(self, carpeta):
        puesto = None if self._expl is None else self._expl['puesto'].copy()
        self._explora_quitar()                       # el empujón de la exploración no es parte del cerebro; el tono va aparte
        self.al_dia()
        self.red.guardar(carpeta)
        aux = dict(gr_prev=self._gr_prev, gr_tasa=self._gr_tasa, tasa_base=self.red.tasa_base)
        if self._golgi_tasa is not None:
            aux['golgi_tasa'] = self._golgi_tasa
        if puesto is not None:
            np.save(os.path.join(carpeta, 'tono_motor.npy'), self._expl['tono'])
            self._explora_poner(puesto)
            aux.update(expl_x=self._expl['x'], expl_media=self._expl['media'], expl_puesto=puesto)
        memoria = self.memoria and not self._memoria_sin_usar()
        if memoria:
            np.save(os.path.join(carpeta, 'syn_l.npy'), self.peso_lento)
            aux['ventana'] = self._ventana
            if self._olivas is not None:
                aux.update(olivas_hz=self._olivas['hz'], olivas_fondo=self._olivas['fondo'], olivas_bloque=self._olivas['bloque'])
            if self._cons_viva:
                np.save(os.path.join(carpeta, 'consigna.npy'), self.consigna)
                if self.gpu is not None:
                    self.gpu.bajar_trazas_consigna(self._cons_prev, self._cons_z)
                aux.update(cons_prev=self._cons_prev, cons_z=self._cons_z)
        if self._mapa is not None:
            np.save(os.path.join(carpeta, 'mapa_muscular.npy'), self._mapa['w'])
            aux.update(mapa_x=self._mapa['x'], mapa_media=self._mapa['media'], mapa_gan=self.red.pr_gan[self._mapa['proy']])
        np.savez(os.path.join(carpeta, 'quimica.npz'), **self.q.estado())
        np.savez(os.path.join(carpeta, 'aux.npz'), **aux)
        meta = dict(formato=FORMATO, t=self.t, fase=self.fase, ruido_f=self.ruido_f, cfg={**self.cfg, **(self._cfg_viva or {})},
                    plast=self.q.plast, desbordes=int(self.desbordes), escala=self.red.escala, semilla=self.red.semilla,
                    historia=self.historia, sueno=self.sueno.estado())
        if memoria:
            meta['memoria'] = self.memoria
        with open(os.path.join(carpeta, 'cerebro.json'), 'w', encoding='utf-8') as f:
            json.dump(meta, f, ensure_ascii=False, indent=1)

    def cargar(self, carpeta, firma=True):
        """Deja el cerebro como estaba el guardado en `carpeta`, sin nada del que hubiera antes en este objeto.

        Las intervenciones del experimento (corrientes externas, fármacos, aportes, aprendizaje o cableado parados)
        siguen como estén; la homeostasis vuelve al ritmo del estado.
        firma=False: también el estado de otro genoma con la misma estructura (cerebro/adaptar.py)."""
        guardado.completar(carpeta)
        if self._mapa is not None:
            self.red.pr_gan[self._mapa['proy']] = 1.0
        self._expl = self._mapa = None               # lo explorado y aprendido hasta aquí era del cerebro anterior
        self.red.cargar(carpeta, firma)
        if self.gpu is not None:
            self.gpu.manda_la_cpu()                  # la tarjeta aún tiene el cerebro anterior: que no pise lo leído
        with open(os.path.join(carpeta, 'cerebro.json'), encoding='utf-8') as f:
            meta = json.load(f)
        aux = dict(np.load(os.path.join(carpeta, 'aux.npz')))
        self.t, self.fase, self.ruido_f = meta['t'], meta['fase'], meta['ruido_f']
        self.red.ajustar_reloj_trazas(self.t)
        self._t_barrido = self.t
        self._cfg_viva = None
        self.cfg.update(meta['cfg'])
        self.q.plast = meta['plast']
        self.desbordes = meta['desbordes']
        self.historia = meta.get('historia', [])
        self.sueno.restaurar(meta.get('sueno', {}))
        self.red.tasa_base[:] = aux.get('tasa_base', self.red.tasa_base0)
        self._cons[...] = 1.0
        if meta.get('memoria'):
            self._cargar_memoria(carpeta, meta['memoria'], aux)
        elif self.memoria:                           # estado sin peso lento en un cerebro que ya vive con memoria: la suya
            self._cargar_memoria(carpeta, self.memoria, aux)
        elif self.fase == 'adulto':
            self._memoria_del_genoma()
        self._gr_prev, self._gr_tasa = aux['gr_prev'], aux['gr_tasa']
        self._golgi_prev = self.red.pop_cuenta[self.red.n_pop_din:].copy()
        self._golgi_tasa = aux['golgi_tasa'] if 'golgi_tasa' in aux else None
        self.q.restaurar(dict(np.load(os.path.join(carpeta, 'quimica.npz'))), seguir=meta.get('formato', 1) >= 2)
        self.red.fijar_sobreproduccion(0.0 if self.fase == 'adulto' else 1.0)
        self.a_la_tarjeta()
        if self.gpu is not None:
            self.gpu.subir_consigna(self._cons)

    def _cargar_memoria(self, carpeta, memoria, aux):
        """Enciende la memoria con esos ajustes y lo que haya guardado de ella en la carpeta; lo que falte, de nuevas."""
        def archivo(nombre):
            f = os.path.join(carpeta, nombre)
            return np.load(f) if os.path.exists(f) else None
        lento, cons = archivo('syn_l.npy'), archivo('consigna.npy')
        if self._syn_l.shape != self.red.syn_w.shape:
            self._syn_l = np.empty_like(self.red.syn_w)
        self._syn_l[...] = self.red.syn_w if lento is None else lento
        self._syn_e2[...] = 0.0
        if cons is not None:
            self._cons[...] = cons
        self.activar_memoria(**memoria)
        if 'ventana' in aux:
            self._ventana[:] = aux['ventana']
        if self._olivas is not None and 'olivas_hz' in aux:
            self._olivas.update(hz=aux['olivas_hz'], fondo=float(aux['olivas_fondo']))
            self._avisan(aux['olivas_bloque'])
        if self._cons_viva and 'cons_z' in aux:
            self._cons_prev[:], self._cons_z[:] = aux['cons_prev'], aux['cons_z']
            if self.gpu is not None:
                self.gpu.activar_consigna(self._cons, self._cons_prev, self._cons_z)
        e = self._expl
        if e is not None:
            tono = archivo('tono_motor.npy')
            e['tono'][:] = 0.0 if tono is None else tono
            if 'expl_x' in aux and aux['expl_x'].size == e['x'].size:
                e['x'][:], e['media'][:] = aux['expl_x'], aux['expl_media']
                self._explora_poner(aux['expl_puesto'])
            else:
                self._explora_poner(self.memoria['explora'] * e['tono'])
        e = self._mapa
        if e is not None:
            w = archivo('mapa_muscular.npy')
            e['w'][:] = 0.0 if w is None else w
            self._mapa_poner(0.0)
            if 'mapa_x' in aux and aux['mapa_x'].size == e['x'].size:
                e['x'][:], e['media'][:] = aux['mapa_x'], aux['mapa_media']
                self.red.pr_gan[e['proy']] = aux['mapa_gan']


class Registro:
    """Series temporales (resolución de 10 ms) de la tasa de grupos de poblaciones
    y del nivel de sustancias.

        reg = Registro(c, {'DA': 'gb.vta.*.DA', 'V1': 'ctx.v1.*.L4'}, quimica=[('DA', 'accumbens')])
        c.avanzar(2000)
        reg.cerrar()
        reg.t, reg.tasas['DA'], reg.quimica['DA@accumbens']
    """

    def __init__(self, cerebro, grupos, quimica=()):
        self.c = cerebro
        self.nombres = list(grupos)
        self.ids = [cerebro.ids(p) for p in grupos.values()]
        self.n = [float(cerebro.red.pop_n[i].sum()) for i in self.ids]
        self.prev = cerebro.red.pop_cuenta.copy()
        self.quim = list(quimica)
        self._t, self._x, self._q = [], [], []
        cerebro.registros.append(self)

    def muestra(self):
        cu = self.c.red.pop_cuenta
        d = cu - self.prev
        self.prev = cu.copy()
        self._t.append(self.c.t)
        self._x.append([d[i].sum() / (n * CICLO * 1e-3) for i, n in zip(self.ids, self.n)])
        if self.quim:
            self._q.append([self.c.q.nivel(s, reg) for s, reg in self.quim])

    def cerrar(self):
        if self in self.c.registros:
            self.c.registros.remove(self)
        self.t = np.array(self._t) / 1000.0
        x = np.array(self._x)
        self.tasas = {n: x[:, k] for k, n in enumerate(self.nombres)} if len(x) else {}
        qq = np.array(self._q)
        self.quimica = {f'{s}@{reg}': qq[:, k] for k, (s, reg) in enumerate(self.quim)} if len(qq) else {}
        return self


class Raster:
    """Registra las espigas individuales de una muestra de neuronas dinámicas.

        ras = Raster(c, {'V1 L4': 'ctx.v1.I.L4', 'Purkinje': 'cbl.crusI.I.purkinje'}, por_grupo=40)
        c.avanzar(1000)
        ras.cerrar()          # ras.t (s), ras.fila (0..n-1), ras.etiquetas [(nombre, fila_ini, fila_fin)]
    """

    def __init__(self, cerebro, grupos, por_grupo=40):
        self.c = cerebro
        r = cerebro.red
        self.fila_de = np.full(r.N, -1, np.int32)
        self.etiquetas = []
        fila = 0
        rng = np.random.default_rng(7)
        for nombre, patron in grupos.items():
            ids = []
            for i in cerebro.ids(patron):
                if r.pop_modo[i] == nk.M_EVENTOS:
                    continue
                ids.append(np.arange(r.pop_ini[i], r.pop_ini[i + 1]))
            if not ids:
                continue
            ids = np.concatenate(ids)
            if len(ids) > por_grupo:
                ids = np.sort(rng.choice(ids, por_grupo, replace=False))
            self.fila_de[ids] = fila + np.arange(len(ids))
            self.etiquetas.append((nombre, fila, fila + len(ids)))
            fila += len(ids)
        self.n = fila
        self._t, self._f = [], []
        cerebro.registros.append(self)

    def muestra(self):
        r = self.c.red
        t = self.c.t
        P = r.n_pop_din
        if self.c.gpu is not None:
            self.c.gpu.anillo_reciente([(t - CICLO + k) & (r.r_anillo - 1) for k in range(CICLO)])
        for k in range(CICLO):
            paso = t - CICLO + k
            slot = paso & (r.r_anillo - 1)
            n = r.anillo_off[slot, P]
            if n:
                f = self.fila_de[r.anillo[slot, :n]]
                f = f[f >= 0]
                if f.size:
                    self._f.append(f)
                    self._t.append(np.full(f.size, paso, np.int32))

    def cerrar(self):
        if self in self.c.registros:
            self.c.registros.remove(self)
        self.t = np.concatenate(self._t) / 1000.0 if self._t else np.zeros(0)
        self.fila = np.concatenate(self._f) if self._f else np.zeros(0, np.int32)
        return self
