# -*- coding: utf-8 -*-
"""p53: ¿sigue el brazo a la corteza motora?

En el puesto del operante (sentado, sin gotas): cuánto de lo que hace el brazo derecho se explica por las
neuronas de salida de M1 que lo mandan.  Si la respuesta que se premia no sale de la corteza, el premio no
tiene a quién reforzar (causa 1 del estudio).

    GENOMA=nuevo PLANTILLA=carpeta [CEREBRO_GUIA=...] python p53_mando.py [segundos=120]
"""
import os
import sys

import numpy as np

import comun
from comun import cerebro
sys.path.insert(0, comun.RAIZ)
from entrenamiento.operante import DT_MS, medida, observacion                              # noqa: E402


def main(op):
    from cerebro.interfaz import Cuerpo
    from p15_precede import grupos_de
    comun.preparar_cuerpo()
    c = cerebro(hilos=6)
    cu = Cuerpo(c, dt_ms=DT_MS, fisiologia=False, compresion=72.0, deglucion='refleja', detalle='minimo')
    c.sueno.fija = 0.0
    r = c.red
    g = grupos_de(c)
    ids = np.asarray(g['m1_et_brazo_I'], np.int64)
    otros = np.asarray(g['m1_et_brazo_D'], np.int64)
    n = int(float(op.get('segundos', 120)) * 1000 / DT_MS)
    # las microzonas de los flexores del hombro y del codo, de cada lado del cuerpo (si el genoma las tiene)
    zon = {}
    for pob in ('bul.oliva.{}.zonas', 'cbl.zonas.{}.purkinje', 'cbl.zonas.{}.nucleo', 'mes.rojo.{}.zonas', 'med.premotora.{}.glu'):
        for lado in 'ID':
            nom = pob.format(lado)
            if nom in r.grupos:
                i0 = int(r.pop_ini[int(c.ids(nom)[0])])
                for sufijo in ('flexor', 'extensor'):
                    v = [np.arange(i0 + a_, i0 + b_) for gname, a_, b_ in r.grupos[nom] if gname in (f'hombro_{sufijo}', f'codo_{sufijo}')]
                    if v:
                        zon[f'{nom} {sufijo}'] = np.concatenate(v)
    Z = {k_: [] for k_ in zon}
    for k in range(400):
        cu.paso(observacion(0.0, k * DT_MS / 1000.0))
    c.al_dia('cuenta'); k0 = np.asarray(r.cuenta, np.float64).copy()
    X, M, O = [], [], []
    for k in range(n):
        accion = cu.paso(observacion(0.0, k * DT_MS / 1000.0))
        x, _ = medida(accion, 'mano')
        c.al_dia('cuenta'); k1 = np.asarray(r.cuenta, np.float64).copy()
        d = k1 - k0
        X.append(x); M.append(d[ids].mean()); O.append(d[otros].mean())
        for k_, v in zon.items():
            Z[k_].append(d[v].mean())
        k0 = k1
    X, M, O = np.array(X), np.array(M) * 1000 / DT_MS, np.array(O) * 1000 / DT_MS
    paso = DT_MS / 1000.0
    v = int(round(0.2 / paso))
    suave = lambda a: np.convolve(a, np.ones(v) / v, 'same')
    Ms, Os = suave(M), suave(O)
    dX = np.gradient(X)
    print(f'brazo derecho: ángulo medio {X.mean():+.4f}, desviación {X.std():.4f};  M1 que lo manda {M.mean():.2f} Hz ({ids.size} neuronas)')
    print('correlación de M1 (media de 0,2 s) con el ángulo del brazo, según el adelanto de M1:')
    for nom, S in (('M1 del brazo premiado', Ms), ('M1 del otro brazo', Os)):
        fila = []
        for lag_s in (0.0, 0.1, 0.2, 0.4, 0.8):
            L = int(round(lag_s / paso))
            fila.append(np.corrcoef(S[:len(S) - L] if L else S, X[L:])[0, 1])
        print(f'    {nom:<22} ' + '  '.join(f'{lag:.1f} s: {x:+.3f}' for lag, x in zip((0.0, 0.1, 0.2, 0.4, 0.8), fila)))
    um = np.percentile(X, 90)
    cruces = np.nonzero((X[1:] > um) & (X[:-1] <= um))[0] + 1
    w = int(round(0.5 / paso))
    antes = np.array([M[i - w:i].mean() for i in cruces if i >= w])
    z = (antes.mean() - M.mean()) / (M.std() / np.sqrt(w) / np.sqrt(max(len(antes), 1)))
    print(f'respuestas (cruces del percentil 90): {len(cruces)};  M1 en el medio segundo anterior {antes.mean():.2f} Hz frente a {M.mean():.2f} de media  (z {z:+.1f}, {100 * (antes.mean() / M.mean() - 1):+.1f} %)')
    print('microzonas del brazo: tasa en el medio segundo anterior a la respuesta frente a su media (z)')
    for k_, v in Z.items():
        v = np.array(v) * 1000 / DT_MS
        a_ = np.array([v[i - w:i].mean() for i in cruces if i >= w])
        if v.std() > 0:
            zz = (a_.mean() - v.mean()) / (v.std() / np.sqrt(w) / np.sqrt(max(len(a_), 1)))
            print(f'    {k_:<34} {v.mean():6.2f} Hz  antes {a_.mean():6.2f}  ({100 * (a_.mean() / max(v.mean(), 1e-9) - 1):+6.1f} %, z {zz:+5.1f})')


if __name__ == '__main__':
    main(dict(a.split('=', 1) for a in sys.argv[1:] if '=' in a))
