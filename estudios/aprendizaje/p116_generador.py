# -*- coding: utf-8 -*-
"""P116. El generador de pasos de la médula: ¿a qué ritmo va, y se pone en hora con las piernas que lleva el maestro?

    PLANTILLA=datos/estado_p40_X_e0.1 CEREBRO_GUIA="..." ESCALA=0.1 DISPOSITIVO=gpu python p116_generador.py [seg=16] [suelto=8]

Sin aprender.  Primero el cuerpo suelto en la lección de los pasos y después llevado por el maestro (α = 1).  De cada pierna:
  Hz         tasa media de los medios centros flexor y extensor
  ritmo      frecuencia de su alternancia (el maestro da un paso completo cada 0,8 s: 1,25 Hz) y qué parte de la variación es suya
  alterna    correlación entre flexor y extensor (-1: alternan) y entre los flexores de las dos piernas (-1: a contrapié)
  en hora    cuánto conserva el generador su sitio en el paso del maestro (1: siempre el mismo; 0: cada uno por su cuenta) y en
             qué momento dispara el flexor (0-0,5 apoyo, 0,5-1 vuelo: lo suyo es 0,5-0,75)
conf=A/B/...   prueba varios ajustes del generador sobre el mismo cerebro (no están en la homeostasis: valen lo mismo que nacidos).
               Cada uno, «clave:factor,…»: sesgo (corriente propia, en nA), cad (cadera), frb (reticular), pie (apoyo), rec
               (recurrencia), cru (freno entre flexor y extensor y entre piernas), sal (sobre las premotoras), cop (copia al cerebelo), a (rapidez de su cansancio: marca el periodo)

También dice cuánto de la fase del maestro se lee en cada población con una regresión sobre sus neuronas, en tramos no vistos.
"""
import os
import sys

import numpy as np

from p38_imitacion import preparar

from entrenamiento.lecciones import LECCIONES                   # noqa: E402
from entrenamiento.maestro import T_PASO                        # noqa: E402

LEE = {'generador': 'med.marcha.*.centro', 'husos': 'ent.propio.*.cuerpo', 'puente motor': 'pon.np.*.motor', 'Purkinje de zona': 'cbl.zonas.*.purkinje',
       'interneuronas de zona': 'cbl.zonas.*.mli', 'M1': 'ctx.m1.*.L5_ET'}


VIAS = {'cad': ('ent.propio.', '.centro'), 'frb': ('bul.frb.', '.centro'), 'pie': ('ent.tacto.', '.centro'), 'rec': ('.centro', '.centro'), 'cru': ('.freno', '.centro'),
        'sal': ('.centro', 'med.premotora.'), 'cop': ('.centro', '.granulo')}


def leer(X, Y, trozos=4):
    """Parte de la variación de Y que se predice desde X en tramos que la regresión no ha visto (la mejor de cinco penalizaciones)."""
    X = X.astype(float)
    X = X[:, X.std(0) > 0]
    n, mejor = len(X), -9.0
    corte = np.linspace(0, n, trozos + 1).astype(int)
    for lam0 in (0.1, 1.0, 5.0, 25.0, 100.0):
        pred = np.zeros_like(Y)
        for a, b in zip(corte[:-1], corte[1:]):
            fuera = np.ones(n, bool)
            fuera[a:b] = False
            mx, my = X[fuera].mean(0), Y[fuera].mean(0)
            A, B = X[fuera] - mx, X[a:b] - mx
            K = A @ A.T
            pred[a:b] = B @ A.T @ np.linalg.solve(K + lam0 * np.trace(K) / len(K) * np.eye(len(K)), Y[fuera] - my) + my
        mejor = max(mejor, 1.0 - ((Y - pred) ** 2).sum() / ((Y - Y.mean(0)) ** 2).sum())
    return mejor


def main(op):
    cu, s = preparar('')
    c, r = cu.c, cu.c.red
    c.cfg.update(eta_e=0.0, eta_i=0.0, eta_gr=0.0)
    con = 'med.marcha.I.centro' in r.nombres
    ids = {k: np.concatenate([np.arange(*r.rango(r.nombres[i])) for i in c.ids(p)]) for k, p in LEE.items() if len(c.ids(p))}
    reg, lec, paso0 = [], [None], cu.paso
    c.al_dia('cuenta')
    antes = [r.cuenta.copy()]

    def paso(obs):
        out = paso0(obs)
        c.al_dia('cuenta')
        d = r.cuenta - antes[0]
        antes[0] = r.cuenta.copy()
        reg.append((lec[0].maestro.fase if lec[0] else 0.0, {k: d[i].astype(np.int16) for k, i in ids.items()},
                    [d[slice(*r.rango(f'med.marcha.{h}.centro', g))].mean() / 0.05 for h in 'ID' for g in ('flexor', 'extensor')] if con else [0.0] * 4))
        return out
    cu.paso = paso
    print(f"{os.environ.get('PLANTILLA', '')}: " + ', '.join(f'{k} {len(i)}' for k, i in ids.items()))
    c.al_dia('ibias', 'syn_w')
    base, pesos, lee, a0 = r.ibias.copy(), {}, op.get('leer', '1') == '1', r.pp_a.copy()
    for q, pr in enumerate(r.proys):
        for k, (o, d) in VIAS.items():
            if con and o in pr.origen and d in pr.destino and 'med.marcha' in pr.origen + pr.destino:
                a, b = int(r.pr_off[q]), int(r.pr_off[q]) + int(r.pr_K[q]) * int(r.pop_n[r.pr_src[q]])
                pesos.setdefault(k, []).append((a, b, r.syn_w[a:b].copy()))
    for conf in op.get('conf', '').split('/'):
        if conf:
            print('==', conf)
        cambios = {k: float(v) for k, v in (x.split(':') for x in conf.split(',') if x)}
        r.ibias[:] = base
        for i in c.ids('med.marcha.*.centro'):
            a, b = r.rango(r.nombres[i])
            r.ibias[a:b] += cambios.get('sesgo', 0.0)
            r.pp_a[i] = a0[i] * cambios.get('a', 1.0)
        for k, L in pesos.items():
            for a, b, w0 in L:
                r.syn_w[a:b] = w0 * cambios.get(k, 1.0)
        c.a_la_tarjeta('ibias', 'syn_w')
        medir(op, s, c, r, reg, lec, ids, con, lee)


def medir(op, s, c, r, reg, lec, ids, con, lee):
    for nombre, alfa, seg in (('suelto', 0.0, float(op.get('suelto', 8))), ('llevado', 1.0, float(op.get('seg', 16)))):
        reg.clear()
        avance = []
        for ep in range(max(1, int(round(seg / 8.0)))):
            lec[0] = LECCIONES['pasos'](s.m, np.random.default_rng(500 + ep))
            lec[0].duracion_s = 8.0
            avance.append(s.episodio(lec[0], alfa, entrenar=False)['adelante_por_minuto'])
        fase, R = np.array([x[0] for x in reg]), np.array([x[2] for x in reg])
        anda = np.abs((np.diff(fase, prepend=fase[0]) % 1.0) - 0.05 / T_PASO) < 1e-6         # el maestro está dando pasos (no parado ni girando)
        if con:
            y = R - R.mean(0)
            dif = y[:, [0, 2]] - y[:, [1, 3]]
            P = np.abs(np.fft.rfft(dif * np.hanning(len(dif))[:, None], axis=0)) ** 2
            f = np.fft.rfftfreq(len(dif), 0.05)
            P[f < 0.3] = 0.0
            k = P.argmax(0)
            pur = [P[max(0, i - 1):i + 2, j].sum() / max(P[:, j].sum(), 1e-9) for j, i in enumerate(k)]
            C = np.corrcoef(R.T) if R.std(0).min() > 0 else np.zeros((4, 4))
            z = [(R[anda, 2 * j] * np.exp(2j * np.pi * ((fase[anda] + 0.5 * j) % 1.0))).sum() / max(R[anda, 2 * j].sum(), 1e-9) for j in (0, 1)]
            print(f"{nombre:<8} adelante {np.mean(avance):+5.1f} m/min | Hz {' '.join(f'{x:5.1f}' for x in R.mean(0))} | ritmo {f[k[0]]:.2f} y {f[k[1]]:.2f} Hz ({pur[0]:.2f}, {pur[1]:.2f}) | alterna: flexor-extensor "
                  f"{C[0, 1]:+.2f} {C[2, 3]:+.2f}, izquierda-derecha {C[0, 2]:+.2f}" +
                  (f" | en hora {abs(z[0]):.2f} {abs(z[1]):.2f}, el flexor dispara en {np.angle(z[0]) / 2 / np.pi % 1:.2f} y {np.angle(z[1]) / 2 / np.pi % 1:.2f}  ({anda.mean():.0%} del tiempo dando pasos)" if alfa else ''))
        if alfa and lee:
            w = np.exp(-np.arange(10) / 2.0)                       # lo que integran las sinapsis y el músculo: unos 100 ms
            Y = np.stack([np.cos(2 * np.pi * fase), np.sin(2 * np.pi * fase)], 1)
            Y = Y * anda[:, None]
            for d in (0, 3):
                fila = []
                for k in ids:
                    X = np.stack([x[1][k] for x in reg]).astype(np.float32)
                    X = np.apply_along_axis(lambda q: np.convolve(q, w)[:len(q)], 0, X) if X.shape[1] < 3000 else X
                    n = len(X) - d
                    fila.append(f'{k} {leer(X[:n], Y[d:]):+.2f}')
                print(f'   el momento del paso {"de ahora" if d == 0 else f"dentro de {d * 0.05:.2f} s"}, leído en: ' + ', '.join(fila))


if __name__ == '__main__':
    main(dict(a.split('=', 1) for a in sys.argv[1:]))
