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

from . import nucleo as nk
from .neuroquimica import Neuroquimica
from .red import GR_THETA, PREC_AZAR, Red, tasa_activa

CICLO = 10          # ms por ciclo de control

# Recambio al azar de las sinapsis plásticas en el adulto (docs/ARQUITECTURA.md, «La red se cablea sola»).
# Las espinas pequeñas van y vienen en horas o días y las grandes duran meses o años (Kasai y otros 2003;
# Holtmaat y otros 2005): la probabilidad de que una espina desaparezca baja con su tamaño (Yasumatsu y otros
# 2008), y el tamaño sigue a la fuerza de la sinapsis (Matsuzaki y otros 2004).  Se miden en el reloj lento,
# el del cuerpo si lo hay (Cerebro.compresion_lenta).
VIDA_DEBIL_S = 86400.0          # vida media de la sinapsis que no se ha reforzado: un día
K_ESTABLE = math.log(365.0)     # la reforzada al máximo vive 365 veces más: un año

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
        self.cfg = dict(
            T_CONS=50, T_HOMEO=250, T_CRECER=200, T_PODAR=1000,
            alfa=0.3, eta_e=0.05, eta_i=0.3, eta_gr=0.15,
            t_act=150, p_base=0.25,
        )
        r = self.red
        self._gr_prev = r.pop_cuenta[r.n_pop_din:].copy()
        self._gr_tasa = np.zeros(r.n_pop_gr)
        self._gr_obj = r.pp_obj[r.n_pop_din:].astype(np.float64)
        self._gr_n = r.pop_n[r.n_pop_din:].astype(np.float64)
        self._coordenadas_de_entrada()
        self._cache_ids = {}
        self.registros = []
        self.historia = []            # instantáneas del desarrollo
        self.t_pared = 0.0            # segundos reales gastados en simular
        self._rng = np.random.default_rng(semilla + 12345)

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
        self.q.aplicar_efectos()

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
        for _ in range(int(round(ms / CICLO))):
            if g is None:
                self.desbordes += nk.correr(self.t, CICLO, r.semilla, float(self.ruido_f), r.n_fuente,
                                            r.n_din, r.n_pop_din, float(GR_THETA), r.BIN, r.POB, r.PP,
                                            r.PRO, r.SIN, r.EST, r.GRA, r.ANI, r.LUT)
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
            if not self.aprendizaje:
                r.pr_eta[:] = 0.0
                r.pr_fda[:] = 0.0
            t = self.t
            if t % cfg['T_CONS'] == 0 and r.lista_da.size:
                if g is None:
                    nk.consolidar(r.lista_da, r.pr_fda, r.pr_dece, r.pop_n, r.PRO, r.SIN)
                else:
                    g.consolidar()
            if t % cfg['T_HOMEO'] == 0:
                self._homeostasis(cfg['T_HOMEO'])
            if self.estructural:
                if t % cfg['T_CRECER'] == 0:
                    if g is None:
                        nk.crecer(t, r.semilla, r.n_din, cfg['t_act'], float(cfg['p_base']), r.BIN, r.POB,
                                  r.PRO, r.CRE, r.SIN, r.hist, r.grado_e, r.grado_i, r.marca)
                    else:
                        g.crecer(t, r.semilla, cfg['t_act'], float(cfg['p_base']))
                if t % cfg['T_PODAR'] == 0:
                    f_azar, k_estable = self._recambio()
                    if g is None:
                        nk.podar(t, r.semilla, r.BIN, r.POB, r.PRO, r.CRE, r.SIN, r.grado_e, r.grado_i,
                                 r.marca, f_azar, k_estable)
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

    def _homeostasis(self, T):
        r, cfg = self.red, self.cfg
        if self.gpu is not None:
            self.gpu.homeostasis(T, cfg['alfa'], cfg['eta_e'], cfg['eta_i'])
        else:
            nk.homeostasis(r.n_fuente, r.n_din, float(T), float(cfg['alfa']), float(cfg['eta_e']),
                           float(cfg['eta_i']), r.pop_de, r.pp_obj, r.pp_hmodo,
                           r.pp_hf if self.fase == 'adulto' else r.pp_hf1, r.cuenta, r.cuenta_prev,
                           r.tasa, r.esc, r.ibias, r.muerta)
        if r.n_pop_gr:
            cu = r.pop_cuenta[r.n_pop_din:]
            tasa = (cu - self._gr_prev) / (self._gr_n * T * 1e-3)
            self._gr_prev = cu.copy()
            self._gr_tasa += cfg['alfa'] * (tasa - self._gr_tasa)
            if cfg['eta_gr'] > 0:
                err = np.clip((self._gr_obj - self._gr_tasa) / self._gr_obj, -3.0, 1.0)
                r.gr_esc[:] = np.clip(r.gr_esc * np.exp(cfg['eta_gr'] * err), 0.05, 20.0)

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
        sináptico lento."""
        self.reposo()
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

    def congelar(self, estructura=True, aprendizaje=False, homeostasis=True):
        """Para experimentos controlados: detiene el cableado, el aprendizaje o la homeostasis."""
        self.estructural = not estructura
        self.aprendizaje = not aprendizaje
        if homeostasis:
            self.cfg.update(eta_e=0.0, eta_i=0.0, eta_gr=0.0)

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
    def guardar(self, carpeta):
        self.al_dia()
        self.red.guardar(carpeta)
        e = self.q.estado()
        np.savez(os.path.join(carpeta, 'quimica.npz'), **e)
        np.savez(os.path.join(carpeta, 'aux.npz'), gr_prev=self._gr_prev, gr_tasa=self._gr_tasa)
        meta = dict(t=self.t, fase=self.fase, ruido_f=self.ruido_f, cfg=self.cfg, plast=self.q.plast,
                    desbordes=int(self.desbordes), escala=self.red.escala, semilla=self.red.semilla,
                    historia=self.historia)
        with open(os.path.join(carpeta, 'cerebro.json'), 'w', encoding='utf-8') as f:
            json.dump(meta, f, ensure_ascii=False, indent=1)

    def cargar(self, carpeta):
        self.red.cargar(carpeta)
        with open(os.path.join(carpeta, 'cerebro.json'), encoding='utf-8') as f:
            meta = json.load(f)
        self.t, self.fase, self.ruido_f = meta['t'], meta['fase'], meta['ruido_f']
        self.red.ajustar_reloj_trazas(self.t)
        self._t_barrido = self.t
        self.cfg.update(meta['cfg'])
        self.q.plast = meta['plast']
        self.desbordes = meta['desbordes']
        self.historia = meta.get('historia', [])
        aux = np.load(os.path.join(carpeta, 'aux.npz'))
        self._gr_prev, self._gr_tasa = aux['gr_prev'], aux['gr_tasa']
        self.q.restaurar(dict(np.load(os.path.join(carpeta, 'quimica.npz'))))
        self.red.fijar_sobreproduccion(0.0 if self.fase == 'adulto' else 1.0)
        self.a_la_tarjeta()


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
            self.c.gpu.anillo_reciente([(t - CICLO + k) & nk.MASCARA for k in range(CICLO)])
        for k in range(CICLO):
            paso = t - CICLO + k
            slot = paso & nk.MASCARA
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
