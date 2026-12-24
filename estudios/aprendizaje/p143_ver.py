# -*- coding: utf-8 -*-
"""P143. ¿Cómo de grande tiene que ser una cosa para que este cerebro sepa dónde está?

Sin simulador: delante de los ojos va una imagen fija a la cabeza, como la que manda el cuerpo (70 x 53 píxeles, 210° x 160°), con un disco que
aparece cada vez en otro sitio.  El cerebro no aprende.  Se apuntan dos cosas:

  lo que sabe   correlación entre dónde está el disco (respecto del ojo) y la mejor lectura lineal del mapa de cada población durante una
                presentación, en presentaciones que no se usaron para ajustarla (cinco partes).  El mapa son las espigas sumadas por trozos de la
                lámina, 8 a lo ancho por 5 a lo alto en cada hemisferio (y cada grupo, si los tiene).  Con una lectura por neurona no valen 60
                presentaciones: no se localizaba ni leyendo la propia retina, donde el disco está por construcción
  lo que hace   correlación entre dónde está el disco (respecto de la cabeza) y hacia dónde van los ojos y el giro que ordena el cuello, y cuánto
                se mueven por cada grado

Un caso es DIAMETRO:LUZ:VAIVEN[:FONDO]: grados, luminancia (0 negro, 1 blanco), grados que se agita a 2 Hz, y el fondo: un número, o la imagen de un
archivo .npy (por omisión, `fondo`).

    CEREBRO_GUIA=... python p143_ver.py PLANTILLA casos=3:0.4:0,12:0.05:0,25:0.05:0 [fondo=0.8] [n=90] [ancho=50] [alto=20] [salida=NOMBRE]
"""
import fnmatch
import json
import math
import os
import sys

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(AQUI)))
sys.path.insert(0, AQUI)
POBS = ['ent.retina.*', 'tal.lgn.*.TC', 'mes.cs.*.superficial', 'mes.cs.*.profundo', 'ctx.v1.*.L23_IT', 'ctx.v1.*.L5_ET', 'ctx.spl.*.L5_ET', 'ctx.fef.*.L5_ET', 'pon.np.*.visaud', 'pon.np.*.motor',
        'pon.frpp.*.exc', 'cbl.verm_post.*.granulo', 'cbl.VI.*.granulo', 'cbl.crusI.*.granulo', 'cbl.VIII.*.granulo']
CAMPO, FORMA, DT = (210.0, 160.0), (53, 70), 20


def imagen(fondo, az, el, diametro, luz):
    """La imagen con un disco: cada píxel lleva la parte de él que el disco tapa."""
    fino = 6
    v, u = np.meshgrid((np.arange(FORMA[0] * fino) + 0.5) / (FORMA[0] * fino), (np.arange(FORMA[1] * fino) + 0.5) / (FORMA[1] * fino), indexing='ij')
    dentro = ((u - 0.5) * CAMPO[0] - az) ** 2 + ((0.5 - v) * CAMPO[1] - el) ** 2 < (diametro / 2.0) ** 2
    tapa = dentro.reshape(FORMA[0], fino, FORMA[1], fino).mean((1, 3))
    return (fondo * (1 - tapa) + luz * tapa).astype(np.float32)


def lee(X, y, partes=5):
    """Correlación de lo leído con lo que había, en lo no visto."""
    X, orden, mejor = X.astype(np.float64), np.random.default_rng(0).permutation(len(y)), -1.0
    for freno in (0.03, 0.3, 3.0, 30.0):
        dice = np.empty(len(y))
        for k in range(partes):
            fuera = orden[k::partes]
            si = np.setdiff1d(orden, fuera)
            m = X[si].mean(0)
            A = X[si] - m
            K = A @ A.T
            a = np.linalg.solve(K + (freno * np.trace(K) / len(K) + 1e-9) * np.eye(len(K)), y[si] - y[si].mean())
            dice[fuera] = (X[fuera] - m) @ (A.T @ a)
        if dice.std() > 0:
            mejor = max(mejor, float(np.corrcoef(dice, y)[0, 1]))
    return mejor


def mapa(r, patron, trozos=(8, 5)):
    """Las neuronas de una población y a qué trozo de su lámina pertenece cada una."""
    ids, cual, n = [], [], 0
    for i, x in enumerate(r.nombres):
        if not fnmatch.fnmatch(x, patron) or x.endswith('.iprgc'):
            continue
        s, alto, G = np.arange(int(r.pop_n[i])), int(r.pop_alto[i]), max(1, len(r.grupos.get(x, [])))
        px, py = (s // alto + 0.5) / ((len(s) + alto - 1) // alto), (s % alto + 0.5) / alto
        a, b = np.minimum((px * G * trozos[0]).astype(int), G * trozos[0] - 1), np.minimum((py * trozos[1]).astype(int), trozos[1] - 1)
        ids.append(int(r.pop_ini[i]) + s)
        cual.append(n + a * trozos[1] + b)
        n += G * trozos[0] * trozos[1]
    return (np.concatenate(ids), np.concatenate(cual), n) if ids else None


def main():
    plantilla, op = sys.argv[1], dict(a.split('=', 1) for a in sys.argv[2:])
    import p127_informacion as p127
    from cerebro.interfaz import Cuerpo
    from cerebro.interfaz.__main__ import cerebro_adulto
    c = cerebro_adulto(carpeta=plantilla, dispositivo=op.get('dispositivo', 'gpu'), verbose=False)
    c.aprendizaje = c.estructural = False
    cu = Cuerpo(c, dt_ms=DT, fisiologia=True, compresion=72.0, detalle='minimo')
    cu.medio.K = 1.0
    r, rng, n = c.red, np.random.default_rng(int(op.get('semilla', 1))), int(op.get('n', 90))
    cuales = {p: mapa(r, p) for p in POBS}
    cuales = {p: x for p, x in cuales.items() if x}
    todas = np.unique(np.concatenate([x[0] for x in cuales.values()]))
    espigas = p127.Espigas(c, todas)
    ancho, alto, ensena = float(op.get('ancho', 50)), float(op.get('alto', 20)), {}

    def paso(img, k):
        a = cu.paso({'vista': {'imagen': img, 'campo': list(CAMPO), 'proyeccion': 'angular', 'mirada': 'recorte'}, 'postura': {'tipo': 'sentado', 'respaldo': True}}, DT)
        return [0.5 * (a['ojos']['I'][e] + a['ojos']['D'][e]) for e in ('azimut', 'elevacion')] + [a['cabeza']['giro'], a['cabeza']['cabeceo']]
    for caso in op['casos'].split(','):
        x = caso.split(':')
        diametro, luz, vaiven, f = float(x[0]), float(x[1]), float(x[2]), ':'.join(x[3:]) or op.get('fondo', '0.8')
        fondo = np.load(f).astype(np.float32) if f.endswith('.npy') else np.full(FORMA, float(f), np.float32)
        S, Y, HACE = [], [], []
        for _ in range(100):
            paso(fondo, 0)
        for _ in range(n):
            az, el = float(rng.uniform(-ancho, ancho)), float(rng.uniform(-alto, alto))
            for k in range(15):
                paso(fondo, k)
            espigas.saca()
            suma, hace = 0, []
            for k in range(50):
                d = vaiven * math.sin(2 * math.pi * 2.0 * k * DT / 1000.0)
                hace.append(paso(imagen(fondo, az + d, el, diametro, luz), k))
                if k == 4:
                    espigas.saca()                         # lo que tarda en llegar
            suma = espigas.saca()
            h = np.array(hace)
            S.append(suma)
            Y.append((az, el))
            HACE.append(h[15:].mean(0))
        S, Y, HACE = np.array(S), np.array(Y), np.array(HACE)
        ret = Y - HACE[:, :2]
        suma = {p: np.stack([np.bincount(cual, x[np.searchsorted(todas, ids)], n_) for x in S]) for p, (ids, cual, n_) in cuales.items()}
        sabe = {p: [round(lee(X, ret[:, e]), 3) for e in (0, 1)] for p, X in suma.items()}
        hace = {nombre: [round(float(np.corrcoef(HACE[:, i], Y[:, e])[0, 1]), 3), round(float(np.polyfit(Y[:, e], HACE[:, i], 1)[0]), 4)]
                for nombre, i, e in (('ojos azimut', 0, 0), ('ojos elevacion', 1, 1), ('cuello giro', 2, 0), ('cuello cabeceo', 3, 1))}
        ensena[caso] = dict(sabe=sabe, hace=hace)
        print(f'\n{diametro:.0f}° de luz {luz:g}, vaivén {vaiven:g}°, fondo {f if len(f) < 9 else "la escena"}', flush=True)
        print('   sabe (azimut elevación):  ' + '  '.join(f'{p.replace("*.", "").replace(".*", "").replace("mes.", "").replace("ctx.", "")} {a:.2f} {b:.2f}' for p, (a, b) in sabe.items()), flush=True)
        print('   hace (correlación, por grado):  ' + '  '.join(f'{k} {a:.2f} ({b:+.3f})' for k, (a, b) in hace.items()), flush=True)
    if op.get('salida'):
        with open(os.path.join(AQUI, 'datos', f'p143_{op["salida"]}.json'), 'w', encoding='utf-8') as fi:
            json.dump(ensena, fi, ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
