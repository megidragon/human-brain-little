# -*- coding: utf-8 -*-
"""¿Favorece el giro el juez del premio de P95 y P106?  Lo que pagaría sobre trayectorias ya grabadas.

Lee, sin modificarlas, trayectorias con t, x, z, rumbo y av (el formato de p105_marcha.py).  No simula ningún cerebro.

    python3 docs/coordinacion/claude/premio_giro.py docs/coordinacion/ensayos/2112/base1.npz docs/coordinacion/ensayos/2112/base2.npz \
        > docs/coordinacion/claude/resultados/premio_giro.txt

Jueces que se comparan, todos sobre los últimos 4 s (80 tics) y con el mismo listón que P106 (mayor que cero y que el
percentil 85 del último minuto, y 3 s de espera entre gotas):
  P95     la suma del avance de cada tic en el rumbo de ese tic (lo que usan P95 y P106)
  inicio  lo que el cuerpo se ha movido en esos 4 s, medido en el rumbo que tenía al empezarlos
  eje     lo mismo, medido en un rumbo fijo del mundo (el del principio de la sesión)
Si el cuerpo no gira, los tres coinciden.  En un giro uniforme de theta radianes en la ventana, «inicio» paga
sin(theta)/theta de lo que paga P95.
"""
import json
import math
from pathlib import Path
import sys

import numpy as np

TIC, VENTANA, HISTORIA, PCT, ESPERA, PRE = 0.05, 80, 1200, 85, 60, 1200
K_GIRO, CADERA_LAT = 0.25, 0.09             # entrenamiento/cinematica.py


def dif(a, b):
    return (a - b + 180.0) % 360.0 - 180.0


def ventanas(x, z, rumbo, av):
    """Para cada tic k: lo que mide cada juez en los 80 tics que acaban en k (menos al principio, cuando aún no hay 80,
    igual que la ventana de P106), y la geometría de ese tramo."""
    n = av.size
    k = np.arange(n)
    a = np.maximum(0, k + 1 - VENTANA)                    # primer punto del tramo
    dx, dz = x[k + 1] - x[a], z[k + 1] - z[a]
    c = np.concatenate([[0.0], np.cumsum(av)])
    g = np.concatenate([[0.0], np.cumsum(dif(rumbo[1:], rumbo[:-1]))])
    camino = np.concatenate([[0.0], np.cumsum(np.abs(av))])

    def en(psi):
        psi = np.radians(psi)
        return -np.sin(psi) * dx + np.cos(psi) * dz
    return dict(k=k, p95=c[k + 1] - c[a], inicio=en(rumbo[a]), eje=en(rumbo[0]), cuerda=np.hypot(dx, dz),
                giro=g[k + 1] - g[a], camino=camino[k + 1] - camino[a])


def juzgar(valor, pre=PRE):
    """El listón de P106 sobre un juez (un valor por tic desde el tic 0): desde el tic `pre`, mayor que cero y que el
    percentil 85 de los 1200 valores anteriores; entre dos gotas, al menos 60 tics.  Devuelve los tics que superan el
    listón y las gotas."""
    supera, gotas, espera = [], [], 0
    for k in range(valor.size):
        espera = max(0, espera - 1)
        if k >= pre and valor[k] > 0 and valor[k] > np.percentile(valor[max(0, k - HISTORIA):k], PCT):
            supera.append(k)
            if espera == 0:
                gotas.append(k)
                espera = ESPERA
    return np.array(supera, int), np.array(gotas, int)


def autocorr(v, paso):
    v = v - v.mean()
    return float((v[paso:] * v[:-paso]).sum() / (v * v).sum())


def informe(ruta):
    with np.load(ruta) as f:
        x, z, rumbo, av = (f[k].astype(np.float64) for k in ('x', 'z', 'rumbo', 'av'))
        fases = json.loads(f['meta'].item()).get('fases_tics') if 'meta' in f.files else None
        grabado = (np.flatnonzero(f['supera']), f['gotas'].astype(int)) if 'supera' in f.files else None
    n = av.size
    giro = dif(rumbo[1:], rumbo[:-1])
    print(f'\n{ruta.name}: {n} tics ({n * TIC:.0f} s)')
    print('  1. Tic a tic')
    print(f'     avance en el rumbo {av.sum():+.2f} m (adelante {av[av > 0].sum():.2f}, atrás {-av[av < 0].sum():.2f}); '
          f'tics adelante {100 * (av > 0).mean():.0f} %, atrás {100 * (av < 0).mean():.0f} %')
    print(f'     giro neto {giro.sum():+.0f}° ({giro.sum() / (n * TIC):+.1f}°/s), acumulado {np.abs(giro).sum():.0f}° ({np.abs(giro).sum() / (n * TIC):.1f}°/s); '
          f'tics en el tope de 8° {100 * (np.abs(giro) > 7.99).mean():.1f} %')
    a = float(av @ giro / (av @ av))
    print(f'     giro que acompaña a cada metro de avance (ajuste por el origen): {a:+.1f}°/m; parecido entre avance y giro del mismo tic '
          f'{np.corrcoef(av, giro)[0, 1]:+.2f}, entre sus tamaños {np.corrcoef(np.abs(av), np.abs(giro))[0, 1]:+.2f}')
    print(f'     (un cuerpo que empuja con un solo pie gira {math.degrees(K_GIRO / (2 * CADERA_LAT)):.1f}° por metro de barrido de ese pie)')
    esp = np.abs(np.fft.rfft(av - av.mean())) ** 2
    f = np.fft.rfftfreq(n, TIC)
    i = 1 + int(np.argmax(esp[1:]))
    banda = (f > 0.5)
    print(f'     ritmo del avance: periodo dominante {1 / f[i]:.2f} s; el {100 * esp[banda].sum() / esp[1:].sum():.0f} % de su variación va a más de 0,5 Hz; '
          f'parecido del avance consigo mismo a 0,25 s {autocorr(av, 5):+.2f}, a 0,5 s {autocorr(av, 10):+.2f}, a 1 s {autocorr(av, 20):+.2f}')

    v = {k_: w_[VENTANA - 1:] for k_, w_ in ventanas(x, z, rumbo, av).items()}     # solo ventanas completas
    k0 = VENTANA - 1
    print('  2. Ventanas de 4 s (todas)')
    print(f"     P95 medio {v['p95'].mean():+.3f} m (desviación {v['p95'].std():.3f}); «inicio» medio {v['inicio'].mean():+.3f} m; cuerda media {v['cuerda'].mean():.3f} m; "
          f"camino medio {v['camino'].mean():.2f} m; giro neto medio en valor absoluto {np.abs(v['giro']).mean():.0f}°")
    print(f"     parecido de P95 con «inicio» {np.corrcoef(v['p95'], v['inicio'])[0, 1]:+.2f}, con «eje» {np.corrcoef(v['p95'], v['eje'])[0, 1]:+.2f}, "
          f"con el tamaño del giro de la ventana {np.corrcoef(v['p95'], np.abs(v['giro']))[0, 1]:+.2f}, con el giro con signo {np.corrcoef(v['p95'], v['giro'])[0, 1]:+.2f}")
    print(f"     el juez se mueve despacio o deprisa: parecido de P95 consigo mismo 1 s después {autocorr(v['p95'], 20):+.2f}, 4 s después {autocorr(v['p95'], 80):+.2f}, "
          f"8 s después {autocorr(v['p95'], 160):+.2f}, 16 s después {autocorr(v['p95'], 320):+.2f}")
    print(f'  3. Lo que pagaría cada juez del tic {PRE} al final ({(n - PRE) * TIC:.0f} s), con el listón de P106')
    S = {}
    rng = np.random.default_rng(2112)
    for juez in ('p95', 'inicio', 'eje'):
        supera, gotas = juzgar(ventanas(x, z, rumbo, av)[juez])
        S[juez] = supera
        i = supera - k0
        j = gotas - k0
        sig = j[j + VENTANA < v['k'].size] + VENTANA
        # ¿son esas ventanas más giradas que las demás?  Frente a correr el mismo patrón de tics a otros momentos
        zona = np.arange(PRE - k0, v['k'].size)
        nulo = [np.abs(v['giro'][zona[(i - zona[0] + d) % zona.size]]).mean() for d in rng.integers(200, zona.size - 200, 2000)]
        print(f"     {juez:6s}: supera el listón el {100 * supera.size / (n - PRE):.0f} % de los tics; {gotas.size} gotas ({gotas.size / ((n - PRE) * TIC / 60):.1f} por minuto). "
              f"En las ventanas premiadas: P95 {v['p95'][j].mean():+.3f} m, «inicio» {v['inicio'][j].mean():+.3f} m, «eje» {v['eje'][j].mean():+.3f} m, "
              f"cuerda {v['cuerda'][j].mean():.3f} m, giro {np.abs(v['giro'][j]).mean():.0f}° "
              f"(todas: {np.abs(v['giro'][zona]).mean():.0f}°; percentil frente a otros momentos {100 * (np.array(nulo) < np.abs(v['giro'][i]).mean()).mean():.0f}); "
              f"P95 de los 4 s siguientes {v['p95'][sig].mean():+.3f} m (media de todas {v['p95'][zona].mean():+.3f})")
    for a_, b_ in (('p95', 'inicio'), ('p95', 'eje')):
        comunes = np.intersect1d(S[a_], S[b_]).size
        print(f'     tics que superan el listón con {a_} y también con {b_}: {100 * comunes / max(1, S[a_].size):.0f} % (por azar, {100 * S[b_].size / (n - PRE):.0f} %)')
    if fases:
        print('  3b. Ensayo de P106: el juez por fases (ventanas de 4 s completas dentro de cada fase)')
        pre, entrena, lavado, post = fases
        if grabado is not None:
            supera, gotas = juzgar(ventanas(x, z, rumbo, av)['p95'], pre)
            dentro = supera < pre + entrena
            contingente = np.array_equal(gotas[gotas < pre + entrena], grabado[1])
            print(f'     el listón rehecho aquí coincide con el `supera` grabado: {np.array_equal(supera[dentro], grabado[0])}; '
                  f'las gotas grabadas ({grabado[1].size}) son las del juez: {contingente}')
        todo = ventanas(x, z, rumbo, av)
        for nombre, a, b in (('referencia', 0, pre), ('entrenamiento', pre, pre + entrena), ('evaluación', pre + entrena + lavado, n)):
            j = todo['p95'][a + VENTANA - 1:b]
            g_ = np.abs(todo['giro'][a + VENTANA - 1:b])
            print(f'     {nombre:13s}: avance {60 * av[a:b].sum() / ((b - a) * TIC):+.2f} m/min; juez medio {j.mean():+.3f} m, desviación {j.std():.3f}; '
                  f'parecido consigo mismo 4 s después {autocorr(j, 80):+.2f}, 8 s {autocorr(j, 160):+.2f}, 16 s {autocorr(j, 320):+.2f}; '
                  f'parecido con el tamaño del giro {np.corrcoef(j, g_)[0, 1]:+.2f}; giro medio de la ventana {g_.mean():.0f}°')
    print('  4. Ruido del juez según lo larga que sea la ventana (suma del avance en el rumbo)')
    c = np.concatenate([[0.0], np.cumsum(av)])
    filas = []
    for seg in (1, 2, 4, 8, 16, 32):
        w = round(seg / TIC)
        v_ = c[w:] - c[:-w]
        filas.append(f'{seg} s: media {v_.mean():+.2f} m, desviación {v_.std():.2f} m, cociente {v_.mean() / v_.std():.2f}')
    print('     ' + ';  '.join(filas))
    print('     (con el mismo avance medio, lo que hace falta que cambie la velocidad para mover el juez una desviación: '
          + ', '.join(f'{seg} s {60 * (c[round(seg / TIC):] - c[:-round(seg / TIC)]).std() / seg:.1f} m/min' for seg in (4, 8, 16)) + ')')


def main():
    print('Lo que paga «inicio» frente a P95 en un giro uniforme durante los 4 s de la ventana: '
          + '  '.join(f'{w}°/s {math.sin(math.radians(4 * w)) / math.radians(4 * w):+.2f}' for w in (5, 10, 20, 45, 60, 90)))
    R = 2 * CADERA_LAT / K_GIRO
    print(f'Marcha con un solo pie que empuja (el otro en el aire): círculo de {R:.2f} m de radio; a los 0,74 m/s del maestro, '
          f'{math.degrees(0.74 / R):.0f}°/s: P95 la paga entera y «inicio» {math.sin(4 * 0.74 / R) / (4 * 0.74 / R):+.2f}')
    for ruta in sys.argv[1:]:
        informe(Path(ruta))


if __name__ == '__main__':
    main()
