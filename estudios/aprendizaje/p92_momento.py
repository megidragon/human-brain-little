# -*- coding: utf-8 -*-
"""
¿Sabe cada parte del cerebro en qué momento del paso está el cuerpo?

El cuerpo anda de dos maneras: llevado por el maestro (lo que pasa en las lecciones) o por un ritmo puesto en la médula
(andando por sí mismo).  De cada población se graban las espigas de hasta 200 neuronas y se intenta leer de ellas, con
una lectura lineal validada en trozos no vistos, la fase del paso (seno y coseno).  1 = la sabe exactamente; 0 = nada.
Es el techo de lo que una regla de aprendizaje podría sacar de esas entradas.  La columna «40» usa solo 40 neuronas,
las entradas excitadoras que recibe una neurona de salida de M1.  «Modulación»: cuánto varía con el paso la tasa de una
neurona media, sobre su media, descontado lo que saldría por azar.

    ESCALA=0.1 DISPOSITIVO=gpu GENOMA=nuevo python p92_momento.py [seg=120]
"""
import math
import sys

import numpy as np
from threadpoolctl import threadpool_limits

from p38_imitacion import grupos, preparar
from p91_marcha_cerebro import JUNTAS, PERIODO, Corriente, fuerzas, vivir

op = dict(x.split('=') for x in sys.argv[1:] if '=' in x)
SEG = float(op.get('seg', 120))
POBS = [('propiocepción (husos)', 'ent.propio.*.cuerpo'), ('tendones', 'ent.tendon.*.cuerpo'), ('tacto', 'ent.tacto.*'),
        ('relevo muscular', 'bul.musculo.*.glu'), ('tálamo muscular', 'tal.vpl.*.musculo'), ('tálamo sensitivo VPL', 'tal.vpl.*.TC'), ('corteza sensitiva S1 L4', 'ctx.s1.*.L4'), ('S1 L2/3', 'ctx.s1.*.L23_IT'),
        ('parietal SPL L2/3', 'ctx.spl.*.L23_IT'), ('musgosas del puente', 'pon.np.*.motor'), ('Purkinje de microzona', 'cbl.zonas.*.purkinje'),
        ('núcleo de microzona', 'cbl.zonas.*.nucleo'), ('tálamo motor VL', 'tal.vl.*.TC'), ('premotora L5 IT', 'ctx.premotor.*.L5_IT'),
        ('M1 L4', 'ctx.m1.*.L4'), ('M1 L2/3', 'ctx.m1.*.L23_IT'), ('M1 L5 IT', 'ctx.m1.*.L5_IT'), ('M1 salida (L5 ET)', 'ctx.m1.*.L5_ET'),
        ('putamen D1', 'gb.putamen.*.dMSN'), ('premotoras de la médula', 'med.premotora.*.glu'), ('motoneuronas', 'sal.medular.*.motoneuronas')]


def cresta(x, y):
    """Regresión regularizada de y sobre x: devuelve la función lam -> pesos.  Con un solo hilo: con varios, el
    álgebra de numpy se queda bloqueada con matrices de 800 cuando el motor de la GPU está cargado."""
    with threadpool_limits(1):
        v, e = np.linalg.eigh(x.T @ x)
        b = e.T @ (x.T @ y)
    return lambda lam: e @ (b / (np.maximum(v, 0.0) + lam)[:, None])


def leer(X, Y, n, rng, rep=3, trozos=6):
    """R² validado de leer Y (seno y coseno) de n neuronas, media de `rep` sorteos."""
    r = []
    for _ in range(rep if n < X.shape[1] else 1):
        x = X[:, rng.permutation(X.shape[1])[:n]]
        x = ((x - x.mean(0)) / (x.std(0) + 1e-6)).astype(np.float64)
        pred = np.zeros_like(Y)
        for idx in np.array_split(np.arange(len(x)), trozos):
            lo, hi = max(0, idx[0] - 20), idx[-1] + 21
            tr = np.r_[0:lo, hi:len(x)]
            # la regularización, con la última quinta parte del entrenamiento
            c = int(0.8 * len(tr))
            p = cresta(x[tr[:c]], Y[tr[:c]])
            lam = min((30, 300, 3000, 30000), key=lambda l: ((Y[tr[c:]] - x[tr[c:]] @ p(l)) ** 2).sum())
            k = cresta(x[tr], Y[tr])(lam)
            pred[idx] = x[idx] @ k
        r.append(1 - ((Y - pred) ** 2).sum() / ((Y - Y.mean(0)) ** 2).sum())
    return float(np.mean(r))


def main():
    from entrenamiento.lecciones import LECCIONES
    from entrenamiento.sesion import PRESION_TONICA
    cu, s = preparar('')
    c, r, m = cu.c, cu.c.red, s.m
    c.aprendizaje = c.estructural = False
    c.sueno.fija = PRESION_TONICA
    rng = np.random.default_rng(3)
    sel = {}
    for nom, pat in POBS:
        ids = [x for x in r.buscar(pat)]
        if not ids:
            print('no existe', pat)
            continue
        por = []
        for x in ids:                                       # la misma cantidad de cada lado
            v = np.arange(*r.rango(x))
            por.append(rng.permutation(v)[:max(1, 200 // len(ids))])
        sel[nom] = np.sort(np.concatenate(por))
    G = grupos(r)
    todo = np.concatenate(list(sel.values()))
    pm = {(j, t, h): G[f'pm_{j}_{t}_{h}'] for j in JUNTAS for t in ('flexor', 'extensor') for h in 'ID'}
    c.vigilar(todo)
    cor = Corriente(c)
    a, b = fuerzas()
    datos = {}
    # ---- 1. llevado por el maestro: la lección de andar, solo los tics en que da pasos
    C, F = [], []
    while len(F) < SEG / 0.05:
        lec = LECCIONES['andar'](m, np.random.default_rng(len(F)))
        orig = lec.tic

        def tic(accion, andado, orig=orig):
            orig(accion, andado)
            C.append(c.cuentas(todo).astype(np.int64))
            F.append(lec.maestro.fase if getattr(lec, '_anda', False) else np.nan)
        lec.tic = tic
        pia = lec.maestro.piernas_andar

        def piernas(*x, lec=lec, pia=pia, **k):
            lec._anda = True
            return pia(*x, **k)
        lec.maestro.piernas_andar = piernas
        for nombre in ('juntar_pies', 'girar', 'quieto'):
            def otro(*x, f=getattr(lec.maestro, nombre), lec=lec, **k):
                for y in f(*x, **k):
                    lec._anda = False
                    yield y
            setattr(lec.maestro, nombre, otro)
        s.episodio(lec, 1.0, entrenar=False)
    datos['llevado por el maestro'] = (np.array(C), np.array(F, float))
    # ---- 2. andando solo, con el ritmo en la médula
    m.libre = lambda x, z: True
    m.colocar(20.0, 34.0, 0.0)
    C, F, av = [], [], [0.0]
    amp = float(op.get('medula', 5))

    def antes(t):
        pares = []
        for l, lado in enumerate('ID'):
            x = math.sin(2 * math.pi * (t / PERIODO + 0.5 * l))
            for k, j in enumerate(JUNTAS):
                for e, tipo in enumerate(('flexor', 'extensor')):
                    pares.append((pm[j, tipo, lado], amp * (b[k, e] + a[k, e] * max(x if e == 0 else -x, 0.0))))
        cor.poner(pares)

    def despues(t, accion, andado):
        av[0] += andado
        C.append(c.cuentas(todo).astype(np.int64))
        F.append((t / PERIODO) % 1.0)
    vivir(cu, m, SEG, antes, despues)
    print(f'andando solo: {av[0] * 60 / SEG:.1f} m/min')
    datos['andando solo (ritmo en la médula)'] = (np.array(C), np.array(F, float))
    for cond, (C, F) in datos.items():
        if op.get('solo') and not cond.startswith(op['solo']):
            continue
        X = np.diff(C, axis=0, prepend=C[:1]).astype(np.float32)
        k = math.exp(-0.05 / 0.1)                           # espigas filtradas con 100 ms, como una sinapsis lenta
        S = np.zeros_like(X)
        for i in range(1, len(X)):
            S[i] = k * S[i - 1] + X[i]
        ok = np.isfinite(F) & (np.arange(len(F)) > 40)
        X, S, f = X[ok], S[ok], F[ok]
        Y = np.stack([np.sin(2 * np.pi * f), np.cos(2 * np.pi * f)], 1)
        print(f'\n== {cond}: {ok.sum()} tics ({ok.sum() * 0.05:.0f} s)')
        print(f'   {"población":28s} {"neuronas":>8s} {"Hz":>6s} {"lee el momento":>15s} {"con 40":>7s} {"al azar":>8s} {"modulación":>11s}')
        i0 = 0
        for nom, ids in sel.items():
            x, y = S[:, i0:i0 + ids.size], X[:, i0:i0 + ids.size]
            i0 += ids.size
            vivos = y.sum(0) > 3
            hz = y.mean() / 0.05
            if vivos.sum() < 5:
                print(f'   {nom:28s} {ids.size:8d} {hz:6.2f}   calladas')
                continue
            x, y = x[:, vivos], y[:, vivos]
            desp = np.roll(Y, len(Y) // 2 + 7, axis=0) if cond.startswith('llevado') else None
            if desp is None:                                # con periodo fijo, el azar es una fase que deriva
                g = 2 * np.pi * np.cumsum(1 + 0.3 * rng.standard_normal(len(Y))) * 0.05 * 0.83
                desp = np.stack([np.sin(g), np.cos(g)], 1)
            z = np.abs(np.exp(2j * np.pi * f) @ y) / y.sum(0)       # fuerza del ritmo de cada neurona
            z0 = np.abs(np.exp(2j * np.pi * rng.permutation(f)) @ y) / y.sum(0)
            mod = 2 * math.sqrt(max(0.0, float((z ** 2).mean() - (z0 ** 2).mean())))
            print(f'   {nom:28s} {vivos.sum():8d} {hz:6.2f} {leer(x, Y, x.shape[1], rng):15.2f} {leer(x, Y, min(40, x.shape[1]), rng):7.2f} '
                  f'{leer(x, desp, x.shape[1], rng):8.2f} {100 * mod:9.0f} %', flush=True)
    np.savez_compressed('datos/p92_momento.npz', **{f'C{i}': v[0].astype(np.int32) for i, v in enumerate(datos.values())},
                        **{f'F{i}': v[1] for i, v in enumerate(datos.values())}, nombres=np.array(list(sel)), tam=np.array([v.size for v in sel.values()]))


if __name__ == '__main__':
    main()
