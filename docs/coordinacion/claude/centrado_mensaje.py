# -*- coding: utf-8 -*-
"""H1 fuera del motor: el mensaje de dopamina que escribe en el mapa muscular y en el tono, tal cual y centrado.

Solo lee datos versionados (estudios/aprendizaje/datos) y no simula ningún cerebro.  Encargo 0005 de Codex.

    python3 docs/coordinacion/claude/centrado_mensaje.py > docs/coordinacion/claude/resultados/centrado_mensaje.txt

Mensaje, por hemisferio y cada 50 ms, como en Cerebro._mensaje:   m = max(d, 0) / (max(d, 0) + 0,5)
Mensaje centrado:   c[k] = m[k] - b[k], con b la media exponencial de m hasta el tic anterior (b[0] = 0, constante de
tiempo tau).  No usa información futura.  «Corregida» divide b por 1 - (1 - a)^k, que es lo que le falta a una media
que empieza en cero; tampoco usa el futuro.

Lo escrito se calcula de dos maneras que no son lo mismo:
  suma        la suma de las actualizaciones  paso · mensaje · media  (no depende del orden y no tiene tope)
  con recorte la simulación de los pesos tic a tic con su tope, como Cerebro._mapa_marca (de -3 a 2) y
              Cerebro._explora_marca (de -3 a 3)

La traza (p95_tr_traza.npy) tiene la dopamina fásica de los dos hemisferios y la exploración filtrada (`media`) de las
160 conexiones del mapa durante 6 min.  No tiene la exploración del tono, ni las gotas, ni el avance.  La exploración
de otras semillas, de sesiones más largas y del tono se regenera con exploracion_semilla.py, que reproduce la del motor
a partir de la semilla y del reloj (apartados 6 y 8).  Allí está también la pregunta de si la dopamina de la traza
dependía de lo explorado.
"""
import json
import math
from pathlib import Path
import sys

import numpy as np

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from exploracion_semilla import CLAVE_MAPA, exploracion  # noqa: E402
D = AQUI.parents[2] / 'estudios' / 'aprendizaje' / 'datos'
DT = 0.05                       # s entre dos marcas (T_CONS)
PASO = 0.025                    # explora_mapa_paso y explora_paso
MAPA_MIN, MAPA_MAX, TONO_MAX = -3.0, 2.0, 3.0
DESFASES = (1, 2, 4, 7.3, 10, 15, 20, 30, 45, 60, 90, 120, 180)
TAUS = (5, 10, 20, 30, 60, 120, 300, math.inf)


def mensaje(d):
    p = np.maximum(d, 0.0)
    return p / (p + 0.5)


def media_causal(m, tau, corregida=False):
    """b[k]: media exponencial de m[0..k-1] con b[0] = 0.  tau infinito: la media acumulada hasta el tic anterior."""
    n, b = m.size, np.zeros(m.size)
    if math.isinf(tau):
        b[1:] = np.cumsum(m)[:-1] / np.arange(1, n)
        return b
    a = 1.0 - math.exp(-DT / tau)
    x = 0.0
    for k in range(1, n):
        x += a * (m[k - 1] - x)
        b[k] = x
    if corregida:
        b[1:] /= 1.0 - (1.0 - a) ** np.arange(1, n)
    return b


def centrar(m, tau=60.0, corregida=False):
    return m - media_causal(m, tau, corregida)


def cos(a, b):
    na, nb = np.linalg.norm(a), np.linalg.norm(b)
    return float(a @ b / (na * nb)) if na > 0 and nb > 0 else float('nan')


def pasos(s):
    return int(round(s / DT))


def escrito(msg, X, desde=0):
    """Suma de actualizaciones (sin el factor PASO)."""
    return msg[desde:] @ X[desde:]


def con_recorte(msg, X, lo, hi, paso=PASO):
    """Pesos tic a tic con su tope.  Devuelve el peso final y cuántos tocaron el tope en algún momento."""
    w, toco = np.zeros(X.shape[1]), np.zeros(X.shape[1], bool)
    for k in range(X.shape[0]):
        w += paso * msg[k] * X[k]
        toco |= (w <= lo) | (w >= hi)
        np.clip(w, lo, hi, out=w)
    return w, int(toco.sum())


def banda(v):
    v = np.asarray(v)
    return f'media {v.mean():+.2f}, de {np.percentile(v, 2.5):+.2f} a {np.percentile(v, 97.5):+.2f}'


def pesos(C, E, hemi, lo, hi):
    """Pesos con recorte y suma sin él.  C: (marcas, variantes, 2 hemisferios); E: (marcas, n); hemi: hemisferio de cada valor."""
    Ch = PASO * C[:, :, hemi]
    w, suma = np.zeros(Ch.shape[1:]), np.zeros(Ch.shape[1:])
    for i in range(E.shape[0]):
        dw = Ch[i] * E[i]
        suma += dw
        w += dw
        np.clip(w, lo, hi, out=w)
    return w, suma


VARIANTES = ('tal cual', 'centrado tau 60 s desde cero', 'centrado tau 60 s corregida')


def variantes(m2):
    """(marcas, 3, 2): el mensaje de los dos hemisferios tal cual y centrado de las dos maneras."""
    return np.stack([m2, np.stack([centrar(m2[:, h], 60.0) for h in (0, 1)], 1),
                     np.stack([centrar(m2[:, h], 60.0, True) for h in (0, 1)], 1)], 1)


HEMI_MAPA, HEMI_TONO = np.tile([0, 1], 80), np.repeat([0, 1], 29)
ZONA_TONO = np.tile(np.arange(29), 2)                      # por bloques: lo comprueba exploracion_semilla.py


def main():
    tr = np.load(D / 'p95_tr_traza.npy').astype(np.float64)
    t, d, X = tr[:, 0], tr[:, 1:3], tr[:, 3:]
    n = len(t)
    M = mensaje(d)
    H = [X[:, 0::2], X[:, 1::2]]                              # conexiones del hemisferio I y del D (alternan en el motor)
    orden = json.loads((AQUI / 'resultados' / 'orden_mapa_w1.json').read_text(encoding='utf-8'))['conexiones']
    assert [c['hemisferio'] for c in orden] == ['I', 'D'] * 80
    pierna = np.array([c['pierna'] for c in orden[0::2]])     # la misma máscara en los dos hemisferios
    LEJOS = [pasos(s) for s in range(20, 341)]                # desfases circulares sin relación con la exploración

    print('1. La traza')
    print(f'   {n} marcas de {1000 * DT:.0f} ms = {n * DT / 60:.0f} min; reloj del cerebro de {t[0] / 1000:.2f} a {t[-1] / 1000:.2f} s')
    print(f'   parecido entre la exploración de los dos hemisferios (misma conexión): {np.corrcoef(H[0].ravel(), H[1].ravel())[0, 1]:+.2f}'
          f' (el motor pone 0,9 en común)')
    print(f'   tamaño de la exploración filtrada (raíz de la media de cuadrados): primeros 5 s {np.sqrt((X[:100] ** 2).mean()):.2f}, '
          f'de 5 a 15 s {np.sqrt((X[100:300] ** 2).mean()):.2f}, resto {np.sqrt((X[300:] ** 2).mean()):.2f}')
    for h in (0, 1):
        m = M[:, h]
        sube = (m[1:] > 0.5) & (m[:-1] <= 0.5)
        por_min = [f'{m[i * 1200:(i + 1) * 1200].mean():.3f}' for i in range(6)]
        print(f'   hemisferio {"ID"[h]}: mensaje medio {m.mean():.4f}; por minuto {" ".join(por_min)}; > 0 el {100 * (m > 0).mean():.0f} % del tiempo; '
              f'subidas por encima de 0,5: {int(sube.sum())} ({sube.sum() / 6:.1f} por minuto)')
    print(f'   parecido entre los mensajes de los dos hemisferios: {np.corrcoef(M.T)[0, 1]:+.2f}')

    print('\n2. Arranque en frío de la media causal (tau = 60 s, empieza en cero)')
    for h in (0, 1):
        m = M[:, h]
        b, bc = media_causal(m, 60.0), media_causal(m, 60.0, True)
        c, cc = m - b, m - bc
        print(f'   hemisferio {"ID"[h]}: mensaje medio de toda la traza {m.mean():.4f}')
        print('      media causal a los ' + '  '.join(f'{s} s {b[pasos(s) - 1]:.4f}' for s in (10, 30, 60, 120, 180, 360))
              + '   corregida: ' + '  '.join(f'{s} s {bc[pasos(s) - 1]:.4f}' for s in (10, 30, 60, 120, 180, 360)))
        tramos = ((0, 60), (60, 180), (180, 360))
        print('      mensaje centrado medio, como parte del mensaje medio (0 = bien centrado, 1 = sin centrar): '
              + '  '.join(f'{a}-{z} s {c[pasos(a):pasos(z)].mean() / m.mean():+.2f}' for a, z in tramos)
              + '   corregida: ' + '  '.join(f'{a}-{z} s {cc[pasos(a):pasos(z)].mean() / m.mean():+.2f}' for a, z in tramos))

    print('\n3. Lo escrito en el mapa (suma de actualizaciones), por hemisferio')
    print('   «paseo» = parecido con la suma de la exploración sin dopamina en el mismo tramo; tamaño = raíz de la media de cuadrados del peso')
    VAR = (('mensaje tal cual', lambda m: m),
           ('centrado, tau 60 s desde cero', lambda m: centrar(m, 60.0)),
           ('centrado, tau 60 s corregida', lambda m: centrar(m, 60.0, True)),
           ('menos la media de toda la traza (usa el futuro: solo referencia)', lambda m: m - m.mean()))
    for h in (0, 1):
        print(f'   hemisferio {"ID"[h]}')
        for nombre, f in VAR:
            c = f(M[:, h])
            celdas = []
            for desde in (0, 60, 180):
                k = pasos(desde)
                w = escrito(c, H[h], k)
                celdas.append(f'desde {desde:3d} s: tamaño {PASO * np.sqrt((w ** 2).mean()):.3f}, paseo {cos(w, H[h][k:].sum(0)):+.2f}')
            print(f'      {nombre:66s} ' + ' | '.join(celdas))

    print('\n4. Desfases circulares del mensaje sobre la misma exploración (lo que haría un control acoplado con la misma semilla)')
    print('   parecido (coseno) entre lo escrito sin desfase y con él.  En el centrado, el control centra su propio mensaje ya corrido.')
    print('   «lejos» = los 321 desfases de 20 a 340 s: lo que sale cuando el mensaje ya no tiene relación con la exploración')
    for desde in (0, 60):
        k0 = pasos(desde)
        print(f'   sumando desde {desde} s')
        for h in (0, 1):
            m = M[:, h]
            filas = (('tal cual', lambda x: x), ('centrado desde cero', lambda x: centrar(x, 60.0)),
                     ('centrado corregida', lambda x: centrar(x, 60.0, True)))
            for nombre, f in filas:
                w0 = escrito(f(m), H[h], k0)
                v = {s: cos(w0, escrito(f(np.roll(m, pasos(s))), H[h], k0)) for s in DESFASES}
                lejos = [cos(w0, escrito(f(np.roll(m, L)), H[h], k0)) for L in LEJOS]
                print(f'      {"ID"[h]} {nombre:20s} ' + ' '.join(f'{s:g}s {v[s]:+.2f}' for s in DESFASES) + f'   lejos: {banda(lejos)}')

    print('\n5. Sensibilidad a tau (suma desde 0 s; media corregida, salvo la columna «desde cero»)')
    print('   queda = parte de lo que escriben las subidas que sobrevive al centrado: proyección sobre lo escrito restando la media de toda la traza')
    print('   teoría de «queda» con la autocorrelación del motor: 1 - 25/(5 + tau) + 16/(4 + tau)')
    for h in (0, 1):
        m = M[:, h]
        ref = escrito(m - m.mean(), H[h])
        crudo = escrito(m, H[h])
        paseo = H[h].sum(0)
        print(f'   hemisferio {"ID"[h]}   (tal cual: paseo {cos(crudo, paseo):+.2f})')
        for tau in TAUS:
            f = lambda x: centrar(x, tau, True)
            w = escrito(f(m), H[h])
            w_cero = escrito(centrar(m, tau), H[h]) if not math.isinf(tau) else crudo
            lejos = [cos(w, escrito(f(np.roll(m, L)), H[h])) for L in LEJOS[::4]]
            teo = 1.0 if math.isinf(tau) else 1.0 - 25.0 / (5.0 + tau) + 16.0 / (4.0 + tau)
            print(f'      tau {tau:>5g} s: tamaño frente a tal cual {np.linalg.norm(w) / np.linalg.norm(crudo):.2f}  paseo {cos(w, paseo):+.2f} '
                  f'(desde cero {cos(w_cero, paseo):+.2f})  queda {float(w @ ref / (ref @ ref)):.2f} (teoría {teo:.2f})  '
                  f'desfase 7,3 s {cos(w, escrito(f(np.roll(m, pasos(7.3))), H[h])):+.2f}  30 s {cos(w, escrito(f(np.roll(m, pasos(30))), H[h])):+.2f}  '
                  f'lejos: {banda(lejos)}')

    print('\n6. Suma frente a pesos con recorte')
    print('   En los 6 min de la traza (mapa, exploración real):')
    for h in (0, 1):
        for nombre, f in (('tal cual', lambda x: x), ('centrado tau 60 s desde cero', lambda x: centrar(x, 60.0)), ('centrado tau 60 s corregida', lambda x: centrar(x, 60.0, True))):
            c = f(M[:, h])
            s = PASO * escrito(c, H[h])
            w, toco = con_recorte(c, H[h], MAPA_MIN, MAPA_MAX)
            print(f'      {"ID"[h]} {nombre:28s}: suma, |w| medio {np.abs(s).mean():.2f} y máximo {np.abs(s).max():.2f}; con recorte, |w| medio {np.abs(w).mean():.2f}; '
                  f'tocaron el tope {toco} de 80; parecido entre las dos {cos(s, w):+.2f}')


    print('   Sesiones de 24 min como las de mapa6.sh (aprendizaje de los 222 a los 1662 s), con la exploración del motor regenerada para')
    print('   40 semillas y el mensaje de la traza repetido 4 veces.  El mensaje es de otra sesión y de otro tramo del reloj, así que no')
    print('   guarda relación con la exploración: dice qué tamaño y cuántos topes se esperan si el premio no informa de nada.')
    C24 = variantes(np.tile(M, (4, 1)))
    OBS = {'mapa': 'observado en mapa6.sh: |w| medio de 1,10 a 1,13; en el tope de 4 a 12 de 160',
           'tono': 'observado en mapa6.sh: |w| medio de 1,44 a 1,66; en el tope de 4 a 6 de 58'}
    for que, lo, hi in (('mapa', MAPA_MIN, MAPA_MAX), ('tono', -TONO_MAX, TONO_MAX)):
        R = []
        for semilla in range(1, 41):
            E = exploracion(semilla, 222000, 4 * n, CLAVE_MAPA, s=0.7) if que == 'mapa' else exploracion(semilla, 222000, 4 * n, ZONA_TONO, mapa=False)
            w, suma = pesos(C24, E, HEMI_MAPA if que == 'mapa' else HEMI_TONO, lo, hi)
            R.append([(np.abs(w[v]).mean(), ((w[v] <= lo + 1e-9) | (w[v] >= hi - 1e-9)).sum(), np.abs(suma[v]).mean(), cos(suma[v], w[v])) for v in range(3)])
        R = np.array(R)
        print(f'   {que} ({E.shape[1]} valores, tope de {lo:g} a {hi:g});  {OBS[que]}')
        for v, nombre in enumerate(VARIANTES):
            r = R[:, v]
            print(f'      {nombre:28s}: con recorte |w| medio {r[:, 0].mean():.2f} (de {r[:, 0].min():.2f} a {r[:, 0].max():.2f}; semillas 1 y 2: {r[0, 0]:.2f} y {r[1, 0]:.2f}), '
                  f'en el tope {r[:, 1].mean():.1f} (de {r[:, 1].min():.0f} a {r[:, 1].max():.0f});  suma sin tope |w| medio {r[:, 2].mean():.2f};  parecido suma-recorte {r[:, 3].mean():+.2f}')

    print('\n7. Lo aprendido en mapa6.sh, separando la pierna del resto (p95_k_*_mapa.npy)')
    ses = {k: np.load(D / f'p95_k_{k}_mapa.npy') for k in ('con1', 'aco1', 'con2', 'aco2')}
    P2 = np.repeat(pierna, 2)                                  # la máscara en el orden del archivo (I, D alternados)
    dif = {s: ses[f'con{s}'] - ses[f'aco{s}'] for s in (1, 2)}
    for grupo, mk in (('pierna, 72', P2), ('resto, 88', ~P2)):
        print(f'   {grupo}: parecido premio-control semilla 1 {cos(ses["con1"][mk], ses["aco1"][mk]):+.2f}, semilla 2 {cos(ses["con2"][mk], ses["aco2"][mk]):+.2f}; '
              f'entre las dos sesiones con premio {cos(ses["con1"][mk], ses["con2"][mk]):+.2f}; '
              f'tamaño de (premio - control): semilla 1 {np.sqrt((dif[1][mk] ** 2).mean()):.2f}, semilla 2 {np.sqrt((dif[2][mk] ** 2).mean()):.2f}; '
              f'parecido de esas diferencias entre semillas {cos(dif[1][mk], dif[2][mk]):+.2f}')
    print('   parte de lo aprendido que es distinta en los dos hemisferios (la que puede hacer girar): '
          + '  '.join(f'{k} {np.sqrt((((v[0::2] - v[1::2]) / 2) ** 2).mean()) / np.sqrt((((v[0::2] + v[1::2]) / 2) ** 2).mean()):.2f}' for k, v in ses.items())
          + '   (tamaño de la parte desigual entre el de la parte común; solo pierna: '
          + '  '.join(f'{k} {np.sqrt((((v[0::2] - v[1::2])[pierna] / 2) ** 2).mean()) / np.sqrt((((v[0::2] + v[1::2])[pierna] / 2) ** 2).mean()):.2f}' for k, v in ses.items()) + ')')

    print('\n8. Qué se espera en P106 si el premio no informa de nada (5 min de entrenamiento desde los 102 s, control corrido 30 s en círculo)')
    print('   Exploración del motor regenerada para las semillas 1 y 2 (la del mapa de la semilla 1 es la de la propia traza).  Mensaje: un')
    print('   tramo de 5 min de la traza; el control recibe ese mismo mensaje corrido 30 s y centra el suyo.  Pesos con recorte.')
    print('   El «tal cual» de la semilla 1 con el tramo 0-300 s es la única fila con exploración y dopamina de la misma sesión.')
    for que, lo, hi in (('mapa', MAPA_MIN, MAPA_MAX), ('tono', -TONO_MAX, TONO_MAX)):
        for semilla in (1, 2):
            E = exploracion(semilla, 102000, 6000, CLAVE_MAPA, s=0.7) if que == 'mapa' else exploracion(semilla, 102000, 6000, ZONA_TONO, mapa=False)
            hemi = HEMI_MAPA if que == 'mapa' else HEMI_TONO
            for tramo in (0, 1200):
                m5 = M[tramo:tramo + 6000]
                wc, _ = pesos(variantes(m5), E, hemi, lo, hi)
                wa, _ = pesos(variantes(np.roll(m5, pasos(30), 0)), E, hemi, lo, hi)
                print(f'   {que}, semilla {semilla}, mensaje de {tramo // 20:3d} a {tramo // 20 + 300} s: ' + ';  '.join(
                    f'{nombre}: parecido premio-control {cos(wc[v], wa[v]):+.2f}, |w| medio {np.abs(wc[v]).mean():.2f} y {np.abs(wa[v]).mean():.2f}, '
                    f'parecido con el paseo {cos(wc[v], E.sum(0)):+.2f}' for v, nombre in ((0, 'tal cual'), (1, 'centrado desde cero'))))


if __name__ == '__main__':
    main()
