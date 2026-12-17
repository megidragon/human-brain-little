# -*- coding: utf-8 -*-
"""Resumen de dos sesiones de p14_operante.py (con premio y su control): la mano y los pesos por grupo.

    python p14_resumen.py CONTINGENTE ACOPLADO"""
import json
import sys

import numpy as np


def main():
    for n in sys.argv[1:]:
        j = json.load(open(f'datos/{n}.json', encoding='utf-8'))
        f = j['filas']
        lin = float(j['op']['linea'])
        fin = lin + j['minutos']
        t = len(f)

        def med(a, b, k):
            v = [x[k] for x in f if a < x['minuto'] <= b]
            return float(np.mean(v)) if v else float('nan')
        tercio = j['minutos'] / 3.0
        tramos = [(0, lin), (lin, lin + tercio), (lin + tercio, lin + 2 * tercio), (lin + 2 * tercio, fin), (fin, t)]
        print(f"{n}: {j['gotas']} gotas; mano menos control por tramos: " + ' | '.join(f"{med(a, b, 'mano') - med(a, b, 'control'):+.4f}" for a, b in tramos)
              + f"; mano: " + ' | '.join(f"{med(a, b, 'mano'):+.4f}" for a, b in tramos) + f"; permiso {med(lin, fin, 'permiso'):.2f}")
        if 'm1_I' in f[0]:
            print('   M1 del brazo, lado que mueve la mano premiada (Hz): ' + ' | '.join(f"{med(a, b, 'm1_I'):.2f}" for a, b in tramos)
                  + ';  resto de ese lado: ' + ' | '.join(f"{med(a, b, 'm1_resto I'):.2f}" for a, b in tramos)
                  + ';  brazo del otro lado: ' + ' | '.join(f"{med(a, b, 'm1_D'):.2f}" for a, b in tramos))
            if 'm1_ext I' in f[0]:
                print('   M1, mapa de los extensores de ese brazo (Hz): ' + ' | '.join(f"{med(a, b, 'm1_ext I'):.2f}" for a, b in tramos))
        # respuestas: veces por minuto que cada mano sube por encima de una línea fija, el percentil 90 de
        # su propia altura en los minutos sin gotas del principio
        z = np.load(f'datos/{n}.npz')
        X, dt = z['X'], float(z['dt'])
        pm = int(round(60000 / dt))
        for col, nom in ((0, 'premiada'), (1, 'control ')):
            x = X[:, col]
            lin_fija = np.percentile(x[:int(lin * pm)], 90)
            sube = (x[1:] > lin_fija) & (x[:-1] <= lin_fija)
            print(f'   respuestas por minuto, mano {nom}: ' + ' | '.join(
                f"{sube[int(a * pm):int(b * pm)].sum() / max(1e-9, b - a):5.1f}" for a, b in tramos)
                + '   tiempo por encima: ' + ' | '.join(f"{(x[int(a * pm):int(b * pm)] > lin_fija).mean():.3f}" for a, b in tramos))
        p = j['pesos']
        ms = sorted(p, key=float)
        for k in p[ms[0]]:
            a, b = p[ms[0]][k], p[ms[-1]][k]
            lento = b[1] if b[1] is not None else b[0]
            print(f"   {k:22s} n {a[2]:6d}  {a[0]:.3f} -> " + ' '.join(f"{p[m][k][0]:.3f}" for m in ms[1:]) + f"   lento final {lento:.3f}  ({lento - a[0]:+.3f})")


if __name__ == '__main__':
    main()
