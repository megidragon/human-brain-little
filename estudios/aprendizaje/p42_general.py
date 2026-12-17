# -*- coding: utf-8 -*-
"""p42: batería de aprendizaje general.  ¿Aprenden todas las partes del cerebro?

Un mismo cerebro adulto pasa por bloques cortos, cada uno un paradigma clásico de un tipo de aprendizaje (música,
condicionamientos, percepción, movimiento guiado, memoria episódica, espacial y de trabajo, olfato y gusto, social,
sueño).  Todo le llega por los sentidos del cuerpo; nada se inyecta en la red.  Antes y después de cada bloque se
hace una foto de TODAS las sinapsis plásticas y de la actividad de TODAS las poblaciones, y se compara con un
bloque de reposo de la misma duración:

  actividad   tasa media de la región en el bloque frente a la del reposo
  cambio      media de |Δw| / w_max de las sinapsis plásticas que LLEGAN a la región, por minuto, frente a la deriva
              del reposo (1 = lo mismo que sin hacer nada)

Con eso se señalan las regiones que no se activan con nada, las que se activan y no cambian, y las que no tienen
ninguna sinapsis plástica de entrada (no pueden aprender por construcción).

    PLANTILLA=carpeta [CEREBRO_GUIA=...] python p42_general.py SALIDA [segundos=120] [bloques=a,b,...] [semilla=1]
    python p42_general.py informe SALIDA
"""
import json
import math
import os
import sys
import time

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, RAIZ)
DATOS = os.path.join(AQUI, 'datos')
ESCALA = float(os.environ.get('ESCALA', '0.1'))
DISPOSITIVO = os.environ.get('DISPOSITIVO', 'gpu')
TIC = 0.05


# ------------------------------------------------------------------------------------------------- el monitor
def region(nombre):
    p = nombre.split('.')
    return '.'.join(p[:2])


class Monitor:
    """Fotos de las sinapsis plásticas y de la actividad de todas las poblaciones."""

    def __init__(self, c):
        from cerebro import nucleo as nk
        self.c, self.r = c, c.red
        r = self.r
        (self.src, self.dst, self.K, self.off, self.coff, _, _, _, self.regla, _, _, _, self.wmax, _) = r.PRO
        self.plasticas = np.nonzero(np.asarray(self.regla) != nk.R_FIJA)[0]
        self.nombre_regla = {nk.R_STDP: 'stdp', nk.R_DA_D1: 'dopamina', nk.R_DA_D2: 'dopamina', nk.R_CEREBELO: 'cerebelo',
                             nk.R_INH: 'inhibitoria'}
        self.regiones = sorted({region(n) for n in r.nombres})
        self.ireg = {x: i for i, x in enumerate(self.regiones)}
        self.reg_pob = np.array([self.ireg[region(n)] for n in r.nombres])
        self.n_reg = np.bincount(self.reg_pob, weights=np.asarray(r.pop_n, np.float64), minlength=len(self.regiones))
        c.al_dia('cuenta')
        self.N = int(r.cuenta.size)
        self.reg_neu = self.reg_pob[np.asarray(r.pop_de[:self.N])]
        self.tgt = r.SIN[0]

    def foto(self):
        c, r = self.c, self.r
        c.al_dia('syn_w', 'syn_cnt', 'cuenta')
        lento = getattr(c, 'peso_lento', None)
        return dict(esp=np.asarray(r.cuenta, np.float64).copy(), w=(lento if lento is not None else r.syn_w).copy(), rapido=r.syn_w.copy(),
                    cnt=r.syn_cnt.copy(), cuenta=np.asarray(r.pop_cuenta, np.float64).copy(), t=c.t,
                    cons=np.asarray(c.consigna, np.float64).copy() if getattr(c, 'consigna', None) is not None else None)

    def comparar(self, a, b):
        """Por región de destino y regla: sinapsis, suma de |Δw|/w_max y de Δw/w_max; y la tasa de cada región."""
        r = self.r
        R = len(self.regiones)
        reglas = ('stdp', 'dopamina', 'cerebelo', 'inhibitoria')
        n = np.zeros((R, 4))
        ab = np.zeros((R, 4))
        sg = np.zeros((R, 4))
        nacen = np.zeros(R)
        mueren = np.zeros(R)
        neto = np.zeros(R)                 # suma, por vía, del valor absoluto de su cambio medio con signo
        dw_s = np.zeros(self.N)            # por neurona de destino: suma y número de sus sinapsis plásticas excitadoras
        dw_n = np.zeros(self.N)
        for p in self.plasticas:
            nS, K = int(r.pop_n[self.src[p]]), int(self.K[p])
            if nS == 0 or K == 0:
                continue
            o, co = int(self.off[p]), int(self.coff[p])
            c0 = a['cnt'][co:co + nS].astype(np.int64)
            c1 = b['cnt'][co:co + nS].astype(np.int64)
            cm = np.minimum(c0, c1)
            tot = int(cm.sum())
            g = self.reg_pob[self.dst[p]]
            nacen[g] += int(np.maximum(c1 - c0, 0).sum())
            mueren[g] += int(np.maximum(c0 - c1, 0).sum())
            if tot == 0:
                continue
            d = (b['w'][o:o + nS * K] - a['w'][o:o + nS * K]).reshape(nS, K)
            m = np.arange(K)[None, :] < cm[:, None]
            d = d[m] / float(self.wmax[p])
            j = reglas.index(self.nombre_regla[int(self.regla[p])])
            n[g, j] += tot
            ab[g, j] += float(np.abs(d).sum())
            sg[g, j] += float(d.sum())
            neto[g] += abs(float(d.sum()))
            if j != 3:
                t = self.tgt[o:o + nS * K].reshape(nS, K)[m]
                t = t[t < self.N] if t.size and t.max() >= self.N else t
                if t.size == d.size:
                    dw_s += np.bincount(t, weights=d, minlength=self.N)[:self.N]
                    dw_n += np.bincount(t, minlength=self.N)[:self.N]
        seg = (b['t'] - a['t']) * 1e-3
        esp = np.bincount(self.reg_pob, weights=b['cuenta'] - a['cuenta'], minlength=R)
        out = dict(segundos=seg, tasa=(esp / np.maximum(self.n_reg, 1) / seg).tolist(), n=n.tolist(), abs=ab.tolist(),
                   sig=sg.tolist(), nacen=nacen.tolist(), mueren=mueren.tolist(), neto=neto.tolist())
        if a['cons'] is not None and a['cons'].size:
            out['consigna'] = float(np.abs(np.log2(np.maximum(b['cons'], 1e-6) / np.maximum(a['cons'], 1e-6))).mean())
        ok = dw_n >= 5
        return out, dict(esp=b['esp'] - a['esp'], seg=seg, dw=np.where(ok, dw_s / np.maximum(dw_n, 1), 0.0), ok=ok)

    def por_neurona(self, neu, ref):
        """Por región: z2, cuánto cambia el reparto de la actividad entre sus neuronas respecto del reposo (1 = lo que da
        el azar); rms, dispersión entre neuronas del cambio medio de sus sinapsis de entrada; r, correlación entre las dos."""
        R = len(self.regiones)
        s_ = neu['seg'] / ref['seg']
        z = (neu['esp'] - s_ * ref['esp']) / np.sqrt(neu['esp'] + s_ * s_ * ref['esp'] + 1.0)
        z2 = np.bincount(self.reg_neu, weights=z * z, minlength=R) / np.maximum(np.bincount(self.reg_neu, minlength=R), 1)
        ok = neu['ok']
        g, d, zz = self.reg_neu[ok], neu['dw'][ok] / (neu['seg'] / 60.0), z[ok]
        n = np.maximum(np.bincount(g, minlength=R), 1)
        md, mz = np.bincount(g, weights=d, minlength=R) / n, np.bincount(g, weights=zz, minlength=R) / n
        vd = np.bincount(g, weights=d * d, minlength=R) / n - md * md
        vz = np.bincount(g, weights=zz * zz, minlength=R) / n - mz * mz
        cov = np.bincount(g, weights=d * zz, minlength=R) / n - md * mz
        with np.errstate(all='ignore'):
            r = np.where((vd > 0) & (vz > 0), cov / np.sqrt(np.maximum(vd * vz, 1e-30)), 0.0)
        return dict(z2=z2.tolist(), rms=np.sqrt(np.maximum(vd, 0)).tolist(), r=np.nan_to_num(r).tolist(),
                    n_neu=np.bincount(g, minlength=R).tolist())


# ------------------------------------------------------------------------------------------------- estímulos
def rejilla(angulo, fase=0.0, n=24, ciclos=3.0):
    y, x = np.mgrid[0:n, 0:n] / float(n) - 0.5
    a = math.radians(angulo)
    return (0.5 + 0.45 * np.sin(2 * math.pi * ciclos * (x * math.cos(a) + y * math.sin(a)) + fase)).astype(np.float32)


def figura(k, n=24):
    """Imágenes distintas y sencillas: cruz, aro, barra, damero, esquina, punto."""
    y, x = np.mgrid[0:n, 0:n] / float(n) - 0.5
    img = np.full((n, n), 0.15, np.float32)
    if k == 0:
        img[(np.abs(x) < 0.08) | (np.abs(y) < 0.08)] = 0.9
    elif k == 1:
        rr = np.hypot(x, y)
        img[(rr > 0.25) & (rr < 0.38)] = 0.9
    elif k == 2:
        img[np.abs(x - y) < 0.1] = 0.9
    elif k == 3:
        img[((x * 6).astype(int) + (y * 6).astype(int)) % 2 == 0] = 0.9
    elif k == 4:
        img[(x > 0.05) & (y > 0.05)] = 0.9
    else:
        img[np.hypot(x + 0.15, y - 0.1) < 0.14] = 0.9
    return img


def cara(n=24):
    y, x = np.mgrid[0:n, 0:n] / float(n) - 0.5
    img = np.full((n, n), 0.2, np.float32)
    img[np.hypot(x / 0.36, y / 0.45) < 1.0] = 0.65
    for ex in (-0.14, 0.14):
        img[np.hypot(x - ex, y + 0.1) < 0.055] = 0.05
    img[(np.abs(x) < 0.12) & (np.abs(y - 0.2) < 0.03)] = 0.1
    return img


GRIS = np.full((24, 24), 0.4, np.float32)
NOTAS = [262, 294, 330, 349, 392, 440, 494, 523]          # do mayor


def tono(hz, db=68, az=0.0):
    return {'fuentes': [{'hz': float(hz), 'db': float(db), 'azimut': float(az), 'distancia': 1.0}]}


def vista(img):
    return {'imagen': img}


# Cada bloque es un generador de observaciones, una por tic de 50 ms.
def b_reposo(n, rng):
    for _ in range(n):
        yield {'vista': vista(GRIS)}


def b_musica(n, rng):
    """Una melodía de ocho notas que se repite con compás (cada cuarta nota, más fuerte) y a ratos una nota cambiada."""
    melodia = [0, 2, 4, 2, 5, 4, 2, 0]
    for k in range(n):
        nota, dentro = divmod(k, 6)                       # 300 ms por nota: 250 de sonido y 50 de silencio
        i = nota % 8
        hz = NOTAS[melodia[i]]
        if (nota // 8) % 5 == 4 and i == 5:               # la nota inesperada
            hz = NOTAS[7]
        o = {'vista': vista(GRIS)}
        if dentro < 5:
            o['oido'] = tono(hz, 72 if i % 4 == 0 else 64)
        yield o


def _ensayos(n, rng, periodo, fn):
    k = 0
    while k < n:
        tipo = int(rng.integers(0, 2))
        for j in range(periodo):
            if k >= n:
                return
            o = {'vista': vista(GRIS)}
            fn(o, tipo, j)
            yield o
            k += 1


def b_apetitivo(n, rng):
    """Tono de 1000 Hz seguido de dulce; tono de 2500 Hz sin nada."""
    def fn(o, tipo, j):
        if 20 <= j < 40:
            o['oido'] = tono(1000 if tipo else 2500)
        if tipo and 36 <= j < 50:
            o['gusto'] = {'dulce': 0.8}
    return _ensayos(n, rng, 80, fn)


def b_miedo(n, rng):
    """Tono de 4000 Hz que acaba con un estímulo nocivo en la mano; tono de 180 Hz sin nada."""
    def fn(o, tipo, j):
        if 20 <= j < 40:
            o['oido'] = tono(4000 if tipo else 180, 72)
        if tipo and 34 <= j < 40:
            o['dolor'] = [{'parte': 'mano', 'lado': 'D', 'intensidad': 0.8, 'radio': 1.0}]
    return _ensayos(n, rng, 100, fn)


def b_parpadeo(n, rng):
    """Tono de 600 Hz de 500 ms que termina junto con un soplo en la cara (condicionamiento del parpadeo)."""
    def fn(o, tipo, j):
        if 10 <= j < 20:
            o['oido'] = tono(600, 70)
        if tipo and 18 <= j < 20:
            o['tacto'] = [{'parte': 'V1_oftalmica', 'lado': lado, 'u': 0.5, 'v': 0.25, 'radio': 0.25, 'presion': 0.95} for lado in 'ID']
    return _ensayos(n, rng, 40, fn)


def b_visual(n, rng):
    """Rejillas: la de 45° se premia, la de 135° no; a ratos una rejilla que se mueve."""
    def fn(o, tipo, j):
        if 10 <= j < 40:
            if tipo:
                o['vista'] = vista(rejilla(45))
            else:
                o['vista'] = vista(rejilla(135, fase=0.6 * j if (j // 10) % 2 else 0.0))
        if tipo and 34 <= j < 46:
            o['gusto'] = {'dulce': 0.7}
    return _ensayos(n, rng, 60, fn)


def b_tacto(n, rng):
    """Vibración en la mano derecha (se premia) frente a presión quieta en la izquierda; caricias en el brazo."""
    def fn(o, tipo, j):
        if 10 <= j < 34:
            if tipo:
                o['tacto'] = [{'parte': 'mano', 'lado': 'D', 'u': 0.5, 'v': 0.5, 'radio': 0.3, 'presion': 0.35,
                               'vibracion': 0.4 * (j % 2)}]
            else:
                o['tacto'] = [{'parte': 'mano', 'lado': 'I', 'u': 0.5, 'v': 0.5, 'radio': 0.3, 'presion': 0.5}]
        elif 40 <= j < 56:
            o['tacto'] = [{'parte': 'brazo', 'lado': 'ID'[tipo], 'u': 0.2 + 0.04 * (j - 40), 'v': 0.5, 'radio': 0.2, 'presion': 0.25,
                           'deslizamiento': 3.0}]
        if tipo and 30 <= j < 40:
            o['gusto'] = {'dulce': 0.6}
    return _ensayos(n, rng, 60, fn)


def b_episodica(n, rng):
    """Seis «episodios»: cada uno, una figura, un tono, un olor y un toque que solo van juntos en él.  Se presentan
    enteros y, de vez en cuando, solo la figura (la clave) para que el resto se complete de memoria."""
    olores = ['rosa', 'menta', 'humo', 'pan', 'limon', 'tierra']
    partes = [('mano', 'D'), ('mano', 'I'), ('brazo', 'D'), ('pierna', 'I'), ('tronco', 'D'), ('pie', 'I')]
    k = 0
    while k < n:
        e = int(rng.integers(0, 6))
        solo_clave = rng.random() < 0.25
        for j in range(50):
            if k >= n:
                return
            o = {'vista': vista(GRIS)}
            if 6 <= j < 40:
                o['vista'] = vista(figura(e))
                if not solo_clave:
                    o['oido'] = tono(NOTAS[e] * 2)
                    o['olfato'] = {olores[e]: 0.6}
                    p, lado = partes[e]
                    o['tacto'] = [{'parte': p, 'lado': lado, 'u': 0.5, 'v': 0.5, 'radio': 0.3, 'presion': 0.4}]
            yield o
            k += 1


def b_espacial(n, rng):
    """Giros de la cabeza con la escena deslizándose en sentido contrario (flujo óptico coherente con el vestíbulo) y
    balanceos; un tercio del tiempo la escena no se mueve aunque la cabeza gire (error para el reflejo vestíbulo-ocular)."""
    escena = np.tile(rejilla(90, n=48, ciclos=5.0)[:24, :], (1, 1))
    k, des = 0, 0.0
    while k < n:
        sentido = 1.0 if rng.random() < 0.5 else -1.0
        quieta = rng.random() < 0.33
        for j in range(40):
            if k >= n:
                return
            w = sentido * 1.5 * math.sin(math.pi * j / 40.0)
            if not quieta:
                des -= w * 0.6
            img = np.roll(escena, int(round(des)), axis=1)[:, :24]
            yield {'vista': vista(img.astype(np.float32)),
                   'cabeza': {'giro': [w, 0.2 * math.sin(j / 6.0), 0.0], 'aceleracion': [0.3 * math.sin(j / 5.0), 0.0, 9.8]}}
            k += 1


def b_trabajo(n, rng):
    """Emparejamiento diferido con la muestra: figura, 2 s sin nada, otra figura; dulce si es la misma."""
    k = 0
    while k < n:
        a = int(rng.integers(0, 3))
        b = a if rng.random() < 0.5 else int((a + 1 + rng.integers(0, 2)) % 3)
        for j in range(120):
            if k >= n:
                return
            o = {'vista': vista(GRIS)}
            if 10 <= j < 30:
                o['vista'] = vista(figura(a))
            elif 70 <= j < 90:
                o['vista'] = vista(figura(b))
            if a == b and 84 <= j < 98:
                o['gusto'] = {'dulce': 0.8}
            yield o
            k += 1


def b_olfato_gusto(n, rng):
    """Un olor que anuncia dulce, otro que anuncia amargo, y un sabor nuevo (ácido) seguido de malestar."""
    k, ens = 0, 0
    while k < n:
        tipo = ens % 3
        ens += 1
        for j in range(80):
            if k >= n:
                return
            o = {'vista': vista(GRIS)}
            if tipo < 2 and 10 <= j < 40:
                o['olfato'] = {('vainilla', 'azufre')[tipo]: 0.7}
            if tipo == 0 and 30 <= j < 46:
                o['gusto'] = {'dulce': 0.8}
            if tipo == 1 and 30 <= j < 46:
                o['gusto'] = {'amargo': 0.7}
            if tipo == 2 and 10 <= j < 26:
                o['gusto'] = {'acido': 0.6, 'umami': 0.3}
            if tipo == 2 and j == 40:
                o['sucesos'] = [{'tipo': 'envenenar', 'dosis': 0.08}]
            yield o
            k += 1


def b_social(n, rng):
    """Una cara delante, una voz y caricias; a ratos la cara se va."""
    k = 0
    while k < n:
        hay = rng.random() < 0.7
        for j in range(100):
            if k >= n:
                return
            o = {'vista': vista(cara() if hay else GRIS)}
            if hay and 10 <= j < 80 and (j // 6) % 2 == 0:
                o['oido'] = {'fuentes': [{'hz': 220.0 + 40.0 * math.sin(j / 3.0), 'db': 62.0, 'azimut': 0.0, 'distancia': 0.6},
                                         {'hz': 900.0 + 300.0 * math.sin(j / 2.0), 'db': 56.0, 'azimut': 0.0, 'distancia': 0.6}]}
            if hay and 30 <= j < 70:
                o['tacto'] = [{'parte': 'V2_maxilar' if j < 50 else 'brazo', 'lado': 'I', 'u': 0.3 + 0.01 * (j - 30), 'v': 0.5, 'radio': 0.2,
                               'presion': 0.25, 'deslizamiento': 3.0, 'temperatura': 34.0}]
            yield o
            k += 1


def b_sueno(n, rng):
    oscuro = np.full((16, 16), 0.01, np.float32)
    for _ in range(n):
        yield {'vista': vista(oscuro), 'postura': {'tipo': 'tumbado', 'respaldo': False}}


BLOQUES = {
    'reposo': (b_reposo, 'reposo (control)'),
    'reposo_b': (b_reposo, 'reposo, segunda mitad (el azar)'),
    'musica': (b_musica, 'música: melodía con compás'),
    'apetitivo': (b_apetitivo, 'tono que anuncia dulce'),
    'miedo': (b_miedo, 'tono que anuncia dolor'),
    'parpadeo': (b_parpadeo, 'tono y soplo en la cara'),
    'visual': (b_visual, 'rejillas, una premiada'),
    'tacto': (b_tacto, 'vibración, presión y caricia'),
    'movimiento': (None, 'movimiento guiado por el maestro (andar y comer)'),
    'episodica': (b_episodica, 'episodios de varios sentidos'),
    'espacial': (b_espacial, 'giros con flujo óptico'),
    'trabajo': (b_trabajo, 'emparejamiento diferido'),
    'olfato_gusto': (b_olfato_gusto, 'olores, sabores y malestar'),
    'social': (b_social, 'cara, voz y caricias'),
    'sueno': (b_sueno, 'sueño'),
    'reposo2': (b_reposo, 'reposo final'),
}


# ------------------------------------------------------------------------------------------------- la sesión
def correr(salida, op):
    from cerebro.interfaz.__main__ import cerebro_adulto
    from cerebro.sueno import PRESION_TONICA
    from entrenamiento.__main__ import _cuerpo
    plantilla = os.environ.get('PLANTILLA') or os.path.join(RAIZ, 'resultados', f'estado_adulto_{ESCALA:g}')
    c = cerebro_adulto(carpeta=plantilla, dispositivo=DISPOSITIVO, hilos=int(os.environ.get('HILOS', '6')))
    cu = _cuerpo(c)
    c.q.plast = float(op.get('plasticidad', 2.0))
    seg = float(op.get('segundos', 120))
    nombres = op['bloques'].split(',') if 'bloques' in op else list(BLOQUES)
    rng = np.random.default_rng(int(op.get('semilla', 1)))
    M = Monitor(c)
    res = []
    tics = []
    ref = None
    paso0 = cu.paso

    def paso(obs=None, dt_ms=None):
        acc = paso0(obs, dt_ms)
        tics.append(np.bincount(M.reg_pob, weights=np.asarray(c.red.pop_cuenta, np.float64), minlength=len(M.regiones)))
        return acc
    cu.paso = paso
    sesion = None
    t0 = time.time()
    for nombre in nombres:
        gen, titulo = BLOQUES[nombre]
        c.sueno.fija = 0.95 if nombre == 'sueno' else PRESION_TONICA
        a = M.foto()
        del tics[:]
        if nombre == 'movimiento':
            from entrenamiento.lecciones import LECCIONES
            from entrenamiento.mundo import Mundo
            from entrenamiento.sesion import Sesion
            sesion = sesion or Sesion(cu, Mundo(1), np.random.default_rng(7), premio='dulce')
            hecho = 0.0
            for lec in ('andar', 'comer') * 8:
                if hecho >= seg:
                    break
                hecho += sesion.episodio(LECCIONES[lec](sesion.m, sesion.rng), 1.0, entrenar=True)['segundos']
        else:
            for obs in gen(int(round(seg / TIC)), rng):
                cu.paso(obs)
        b = M.foto()
        x, neu = M.comparar(a, b)
        if ref is None:
            ref = neu
        x.update(M.por_neurona(neu, ref))
        # modulación: varianza de la tasa de la región en tramos de 0,5 s (lo que la mueven los estímulos)
        T = np.diff(np.array(tics), axis=0)
        k = (T.shape[0] // 10) * 10
        tr = T[:k].reshape(-1, 10, T.shape[1]).sum(1) / np.maximum(M.n_reg, 1)[None, :] / 0.5
        x['modulacion'] = tr.std(0).tolist()
        x.update(bloque=nombre, titulo=titulo)
        res.append(x)
        print(f'{nombre:<13} {x["segundos"]:5.0f} s simulados  ({time.time() - t0:.0f} s)', flush=True)
    os.makedirs(DATOS, exist_ok=True)
    with open(os.path.join(DATOS, salida + '.json'), 'w', encoding='utf-8') as f:
        json.dump(dict(regiones=M.regiones, neuronas=M.n_reg.tolist(), bloques=res, plantilla=plantilla, escala=ESCALA,
                       guia=os.environ.get('CEREBRO_GUIA', '')), f)
    informe(salida)


# ------------------------------------------------------------------------------------------------- el informe
def informe(salida, minimo=200):
    with open(os.path.join(DATOS, salida + '.json'), encoding='utf-8') as f:
        D = json.load(f)
    regs, B = D['regiones'], D['bloques']
    por = {x['bloque']: x for x in B}
    nulo = por.get('reposo_b')
    otros = [x for x in B if not x['bloque'].startswith('reposo')]
    if nulo is None or not otros:
        print('hacen falta reposo, reposo_b y algún bloque')
        return
    nombres = [x['bloque'] for x in otros]
    vig = np.array([b != 'sueno' for b in nombres])
    nsin = np.max([np.array(x['n'])[:, :3].sum(1) for x in B], 0)
    val = nsin >= minimo
    A = lambda k, xs: np.array([x[k] for x in xs], float)                      # noqa: E731
    rms0 = np.maximum(np.maximum(por['reposo']['rms'], nulo['rms']), 2e-5)
    Z = A('z2', otros) / np.maximum(nulo['z2'], 0.5)[None, :]                  # actividad: cuánto se reparte distinto que en reposo
    RM = A('rms', otros) / rms0[None, :]                                       # sinapsis: dispersión del cambio entre neuronas
    RR = A('r', otros)
    mins = lambda x: x['segundos'] / 60.0                                      # noqa: E731
    ne0 = np.maximum(np.max([np.array(x['neto']) / np.maximum(np.array(x['n']).sum(1), 1) / mins(x) for x in (por['reposo'], nulo)], 0), 2e-6)
    NE = np.array([np.array(x['neto']) / np.maximum(np.array(x['n']).sum(1), 1) / mins(x) for x in otros]) / ne0[None, :]
    UA, UR, UN = 1.5, 1.4, 2.0
    L = [f'# Batería de aprendizaje general · {salida}', '',
         f"Plantilla `{os.path.relpath(D['plantilla'], RAIZ)}`, escala {D['escala']:g}"
         + (f", ensayo de la guía `{D['guia']}`" if D.get('guia') else '') + '.  Bloques de '
         + f"{otros[0]['segundos']:.0f} s; todo entra por los sentidos del cuerpo.", '',
         '- **act**: cuánto cambia el reparto de la actividad entre las neuronas de la región respecto del primer reposo, '
         'dividido entre lo que cambia de un reposo al siguiente (1 = como el azar).',
         '- **sin**: dispersión, entre las neuronas de la región, del cambio medio de sus sinapsis plásticas excitadoras de '
         'entrada, dividida entre la del reposo (1 = como sin hacer nada).  Si unas neuronas aprenden y otras no, sube.',
         '- **neto**: cambio medio con signo de cada vía que llega a la región, entre el del reposo.',
         '- **r**: correlación, entre neuronas, de cuánto se activó cada una con cuánto cambiaron sus entradas.',
         '', '## Por bloque', '',
         '| Bloque | Regiones más activadas (act) | Regiones cuyas sinapsis más cambian (sin; n = neto) |', '|---|---|---|']
    for i, x in enumerate(otros):
        a = [j for j in np.argsort(-Z[i]) if not regs[j].startswith(('ent.', 'sal.')) and Z[i, j] > UA][:10]
        o = [j for j in np.argsort(-np.where(val, np.maximum(RM[i], NE[i] / 2), 0)) if val[j] and (RM[i, j] > UR or NE[i, j] > UN)][:10]
        L.append(f"| {x['titulo']} | " + ', '.join(f'{regs[j]} ×{Z[i, j]:.1f}' for j in a) + ' | '
                 + ', '.join(f'{regs[j]} ×{RM[i, j]:.1f}' + (f' (n ×{NE[i, j]:.0f})' if NE[i, j] > UN else '') for j in o) + ' |')
    L += ['', '## Por región', '',
          '| Región | Neuronas | Sinapsis plásticas exc. | Mayor act (×) | En | Bloques activada | Mayor sin (×) | En | Bloques con cambio | Mayor neto (×) | r en su bloque más activo |',
          '|---|---:|---:|---:|---|---:|---:|---|---:|---:|---:|']
    cat = dict(aprende=[], activa_no_cambia=[], cambia_sin_activarse=[], sorda=[], pocas=[], sin_plast=[], sin_plast_activa=[])
    for j, g in enumerate(regs):
        if g.startswith('ent.'):
            continue
        za = np.where(vig, Z[:, j], 0)
        im = int(np.argmax(za))
        na = int(np.sum(za > UA))
        if nsin[j] == 0:
            (cat['sin_plast_activa'] if na else cat['sin_plast']).append(f'{g} (act ×{za[im]:.1f} en {nombres[im]})' if na else g)
            L.append(f"| {g} | {D['neuronas'][j]:.0f} | 0 | {za[im]:.1f} | {nombres[im]} | {na} | - | - | - | - | - |")
            continue
        cambia = (RM[:, j] > UR) | (NE[:, j] > UN)
        ic = int(np.argmax(np.maximum(RM[:, j], NE[:, j] / 2)))
        nc = int(cambia.sum())
        L.append(f"| {g} | {D['neuronas'][j]:.0f} | {nsin[j]:.0f} | {za[im]:.1f} | {nombres[im]} | {na} | {RM[:, j].max():.2f} | {nombres[ic]} | {nc} | "
                 f"{NE[:, j].max():.1f} | {RR[im, j]:+.2f} |")
        if not val[j]:
            cat['pocas'].append(g)
        elif nc and na:
            cat['aprende'].append(f'{g} ({nc})')
        elif nc:
            cat['cambia_sin_activarse'].append(f'{g} ({nc})')
        elif na:
            cat['activa_no_cambia'].append(f'{g} (act ×{za[im]:.1f} en {nombres[im]}, sin ×{RM[:, j].max():.2f})')
        else:
            cat['sorda'].append(f'{g} (act ×{za[im]:.1f}, sin ×{RM[:, j].max():.2f})')
    T = [('aprende', 'Se activan y sus sinapsis cambian (entre paréntesis, en cuántos bloques)'),
         ('cambia_sin_activarse', 'Sus sinapsis cambian sin que cambie el reparto de su actividad'),
         ('activa_no_cambia', 'Se activan y sus sinapsis no cambian más que en reposo'),
         ('sorda', 'Ni se activan ni cambian con ningún bloque'),
         ('sin_plast_activa', 'Se activan y no tienen ninguna sinapsis plástica de entrada'),
         ('sin_plast', 'Sin sinapsis plásticas de entrada y sin activarse'),
         ('pocas', f'Con menos de {minimo} sinapsis plásticas a esta escala (no se juzgan)')]
    L += ['', '## Señaladas', '']
    for k, t in T:
        L += [f'**{t}** · {len(cat[k])}: ' + ', '.join(cat[k]), '']
    cons = [(x['bloque'], x.get('consigna')) for x in B if x.get('consigna') is not None]
    if cons:
        L += ['**Consigna de la corteza motora** (cambio medio, en octavas, por bloque): '
              + ', '.join(f'{b} {v:.4f}' for b, v in cons), '']
    texto = '\n'.join(L) + '\n'
    with open(os.path.join(DATOS, salida + '.md'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(texto)
    print(texto[texto.index('## Por bloque'):texto.index('## Por región')])
    print(texto[texto.index('## Señaladas'):])


if __name__ == '__main__':
    if sys.argv[1] == 'informe':
        informe(sys.argv[2])
    else:
        correr(sys.argv[1], dict(a.split('=', 1) for a in sys.argv[2:]))
