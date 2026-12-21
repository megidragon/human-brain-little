# -*- coding: utf-8 -*-
"""¿Qué criterio de éxito aguanta el control positivo sintético de P108?  Cuentas fuera del motor.  Encargo 0008 de Codex.

    python3 docs/coordinacion/claude/control_positivo_criterio.py docs/coordinacion/ensayos/2112 > docs/coordinacion/claude/resultados/control_positivo_criterio.txt

Repite el montaje de estudios/aprendizaje/p108_control_positivo.py (sin modificarlo) en 200 exploraciones que no son las
del piloto y cambia de una en una las cosas que pueden confundirlo: cuánto se desplaza el calendario del control, cómo se
reparten las gotas, si la respuesta a cada gota es siempre la media o una de las 72 respuestas reales, y con qué se
decide que salió bien.  No simula ningún cerebro: solo suma mensaje por exploración, que es lo que hace la regla.

Medidas del peso de la diana (primer par de pierna, conexiones 2 y 3; se usa la media de los dos lados):
  puesto   primero y positivo en los dos lados entre los 80 de cada lado (criterio de P108).
  z dentro (diana − media de los otros 79 pares) / desviación de los otros 79, en un solo ensayo.
  z par    lo mismo sobre la resta premio − control, par a par.
«Falsos» es cuántas veces da positivo donde no hay nada que encontrar: en el control solo, o en la resta de dos controles.
"""
import math
from pathlib import Path
import sys

import numpy as np

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from exploracion_semilla import CLAVE_MAPA, PASO, exploracion  # noqa: E402
from p106_exploracion import leer  # noqa: E402

TIC, TAU, MARCAS, T_ON = 0.05, 60.0, 6000, 102000
PAR = 1                                              # conexiones 2 y 3
DESFASES = (7.3, 15.0, 30.0, 60.0, 150.0)
SEMILLAS = range(101, 301)


def respuestas(carpeta):
    """Un segundo antes y cuatro después de cada gota completa de los dos controles originales.  (gotas, 100, 2)."""
    seg = []
    for i in (1, 2):
        d = leer(carpeta / f'original_aco{i}.npz')
        pre, entrena = d['meta']['fases_tics'][:2]
        g = d['gotas'] + 1 - pre
        g = g[(g >= 20) & (g + 80 <= entrena)]
        seg.append(d['traza'][g[:, None] + np.arange(-20, 80), 1])
    return np.concatenate(seg)


def calendario(marca, percentil, espera):
    elegidos = []
    for i in np.flatnonzero(marca > np.percentile(marca, percentil)):
        if not elegidos or i - elegidos[-1] >= espera:
            elegidos.append(i)
    return np.array(elegidos, int)


def mensaje(gotas, fondo, resp, marcas=MARCAS):
    """resp: (40, 2) para todas las gotas o (n, 40, 2), una por gota.  Como en P108, la respuesta sustituye al fondo."""
    m = np.tile(fondo, (marcas, 1))
    for j, k in enumerate(gotas):
        r = resp if resp.ndim == 2 else resp[j]
        n = min(len(r), marcas - k - 1)
        m[k + 1:k + 1 + n] = r[:n]
    return m


def corregido(M):
    """Mensaje menos su media exponencial anterior, corregida por el arranque.  M: (marcas, columnas)."""
    a = -math.expm1(-TIC / TAU)
    b, x = np.zeros_like(M), np.zeros(M.shape[1])
    for k in range(1, len(M)):
        x = x + a * (M[k - 1] - x)
        b[k] = x
    b[1:] /= -np.expm1(-np.arange(1, len(M)) * TIC / TAU)[:, None]
    return M - b


def pesos(M, E):
    """M: (marcas, casos, 2).  Devuelve (casos, 2, 80): el peso de cada conexión, por lado."""
    return PASO * np.stack([M[:, :, 0].T @ E[:, 0::2], M[:, :, 1].T @ E[:, 1::2]], 1)


def z(p):
    otros = np.delete(p, PAR)
    return (p[PAR] - otros.mean()) / otros.std()


def primero(w):
    return all(w[h, PAR] > 0 and w[h, PAR] >= w[h].max() for h in (0, 1))


def main(carpeta):
    R = respuestas(carpeta)
    fondo, media = R[:, :20].mean((0, 1)), R[:, 20:60].mean(0)
    area = R[:, 20:60].sum(1).mean(1)
    print(f'0. Respuesta real a una gota en los controles originales ({len(R)} gotas): fondo {fondo[0]:.4f}/{fondo[1]:.4f}; suma del mensaje en 2 s, '
          f'media {area.mean():.2f}, desviación {area.std():.2f}, mínimo {area.min():.2f}, máximo {area.max():.2f}; de 2 a 4 s queda {R[:, 60:].sum(1).mean():.2f} '
          f'(fondo de 2 s: {40 * fondo.mean():.2f})')

    print('\n1. Cuánto dura el parecido de la marca de exploración consigo misma (teoría: 5·exp(−L/5) − 4·exp(−L/4))')
    E = {s: exploracion(s, T_ON, MARCAS, CLAVE_MAPA, s=0.7) for s in list(SEMILLAS) + [1, 2]}
    T = {s: e[:, 2:4].mean(1) for s, e in E.items()}
    for L in (3.0,) + DESFASES:
        n = round(L / TIC)
        r = np.mean([np.corrcoef(T[s][:-n], T[s][n:])[0, 1] for s in SEMILLAS])
        print(f'   {L:5.1f} s: {r:+.3f} (teoría {5 * math.exp(-L / 5) - 4 * math.exp(-L / 4):+.3f})')
    lados = np.mean([np.corrcoef(E[s][:, 2], E[s][:, 3])[0, 1] for s in SEMILLAS])
    print(f'   Parecido entre la marca del lado I y la del D de la diana: {lados:+.2f}.  Los dos lados no son dos pruebas.')

    rng = np.random.default_rng(2112)
    CAL = {'decil, espera 3 s (P108)': (90, 60), 'cuartil, espera 20 s': (75, 400)}
    casos = [('premio', None)] + [(f'control {L:g} s', round(L / TIC)) for L in DESFASES]
    res = {}
    for cal, (pct, espera) in CAL.items():
        for s in list(SEMILLAS) + [1, 2]:
            g = calendario(T[s], pct, espera)
            grupos = 1 + int(np.count_nonzero(np.diff(g) > 180))
            for modelo in ('media', 'real'):
                resp = media if modelo == 'media' else R[rng.integers(len(R), size=len(g)), 20:60]
                M = np.stack([mensaje(g if d is None else np.sort((g + d) % MARCAS), fondo, resp) for _, d in casos], 1)
                for regla, C in (('original', M), ('corregido', corregido(M.reshape(MARCAS, -1)).reshape(M.shape))):
                    res[cal, modelo, regla, s] = pesos(C, E[s]), len(g), grupos

    print('\n2. Comprobación con las dos semillas del piloto (calendario de P108, respuesta media de 2 s): peso I y D de la diana y puesto')
    for s in (1, 2):
        for regla in ('original', 'corregido'):
            w = res['decil, espera 3 s (P108)', 'media', regla, s][0]
            for j in (0, 3):
                print(f'   ruido {s}, {casos[j][0]:14s}, {regla:9s}: {w[j, 0, PAR]:+.3f} {w[j, 1, PAR]:+.3f}; puestos '
                      + ' '.join(str(1 + np.count_nonzero(w[j, h] > w[j, h, PAR])) for h in (0, 1)))

    print('\n3. Doscientas exploraciones (101 a 300).  Aciertos = % con premio según la diana.  Falsos = % donde no hay nada: control de 30 s solo,')
    print('   o resta de dos controles (30 s y 150 s).  Umbral de z: 3.')
    print('   calendario                | respuesta | mensaje   | gotas (rachas) | puesto: aciertos, falsos | z dentro: mediana, aciertos, falsos | z par: mediana, aciertos, falsos')
    for cal in CAL:
        for modelo in ('media', 'real'):
            for regla in ('original', 'corregido'):
                W = [res[cal, modelo, regla, s] for s in SEMILLAS]
                pm = np.array([w.mean(1) for w, _, _ in W])                    # (semillas, casos, 80)
                zd = np.array([z(p[0]) for p in pm]); zf = np.array([z(p[3]) for p in pm])
                zp = np.array([z(p[0] - p[3]) for p in pm]); zn = np.array([z(p[3] - p[5]) for p in pm])
                print(f'   {cal:25s} | {modelo:9s} | {regla:9s} | {np.mean([n for _, n, _ in W]):4.1f} ({np.mean([k for _, _, k in W]):.1f})'
                      f'     | {100 * np.mean([primero(w[0]) for w, _, _ in W]):3.0f} %, {100 * np.mean([primero(w[3]) for w, _, _ in W]):3.0f} %'
                      f'              | {np.median(zd):+5.1f}, {100 * (zd > 3).mean():3.0f} %, {100 * (zf > 3).mean():3.0f} %'
                      f'             | {np.median(zp):+5.1f}, {100 * (zp > 3).mean():3.0f} %, {100 * (zn > 3).mean():3.0f} %')

    print('\n4. ¿Importa cuánto se desplaza el control?  Peso medio de la diana en el control, como fracción del peso con premio (media ± desviación')
    print('   entre exploraciones), y z par mediano.  Calendario de P108.')
    for modelo in ('media', 'real'):
        for regla in ('original', 'corregido'):
            pm = np.array([res['decil, espera 3 s (P108)', modelo, regla, s][0].mean(1) for s in SEMILLAS])
            ref = pm[:, 0, PAR].mean()
            print(f'   respuesta {modelo}, {regla:9s}: premio {ref:+.2f} (±{pm[:, 0, PAR].std():.2f}); ' + ';  '.join(
                f'{casos[j][0][8:]} {pm[:, j, PAR].mean() / ref:+.2f} ±{pm[:, j, PAR].std() / ref:.2f}, z {np.median([z(p[0] - p[j]) for p in pm]):.1f}' for j in range(1, len(casos))))
            otros = np.delete(pm[:, 0], PAR, axis=1)
            print(f'      los otros 79 pares con premio: media {otros.mean() / ref:+.2f}, desviación dentro de un ensayo {otros.std(1).mean() / ref:.2f}, el mayor {otros.max(1).mean() / ref:.2f}')

    del E, res
    print('\n5. ¿Y con más minutos?  Calendario de P108, cien exploraciones (301 a 400), respuesta real distinta en cada gota.  El peso se da en')
    print('   desviaciones de los otros 79 pares (z dentro).  Falsos: el control de 30 s.')
    dur = (5, 10, 15, 30)
    out = {(n, r): [] for n in dur for r in ('original', 'corregido')}
    for s in range(301, 401):
        Es = exploracion(s, T_ON, 1200 * dur[-1], CLAVE_MAPA, s=0.7)
        for n in dur:
            marcas = 1200 * n
            e = Es[:marcas]
            g = calendario(e[:, 2:4].mean(1), 90, 60)
            M = np.stack([mensaje(k, fondo, R[rng.integers(len(R), size=len(k)), 20:60], marcas) for k in (g, np.sort((g + 600) % marcas))], 1)
            for regla, C in (('original', M), ('corregido', corregido(M.reshape(marcas, -1)).reshape(M.shape))):
                w = pesos(C, e)
                out[n, regla].append((z(w[0].mean(0)), z(w[1].mean(0)), primero(w[0]), primero(w[1]), len(g), 1 + np.count_nonzero(np.diff(g) > 180)))
    for (n, regla), v in out.items():
        v = np.array(v, float)
        print(f'   {n:2d} min, {regla:9s}: {v[:, 4].mean():4.1f} gotas en {v[:, 5].mean():4.1f} rachas; z mediana {np.median(v[:, 0]):+.1f}, el 10 % peor {np.percentile(v[:, 0], 10):+.1f}; '
              f'z > 3: {100 * (v[:, 0] > 3).mean():3.0f} %, falsos {100 * (v[:, 1] > 3).mean():.0f} %;  z > 2,5: {100 * (v[:, 0] > 2.5).mean():3.0f} %, falsos {100 * (v[:, 1] > 2.5).mean():.0f} %;  '
              f'primero en los dos lados: {100 * v[:, 2].mean():3.0f} %, falsos {100 * v[:, 3].mean():.0f} %')


if __name__ == '__main__':
    main(Path(sys.argv[1]))
