# -*- coding: utf-8 -*-
"""P123. ¿Qué sabe el cerebelo del brazo mientras el maestro coge y mueve cosas, y con cuánto ruido?

El maestro lleva el brazo derecho (α = 1, sin aprender) y se apuntan las espigas de las granulosas del lóbulo VIII de ese lado, las de
los husos y las del tacto del cuerpo, la postura, si lleva algo en la mano y lo que pide el maestro.  Después, sin cerebro, en la parte
que no se ha usado para ajustar:

  lo que se puede leer   correlación entre lo que pide el maestro (o si lleva algo) y la mejor lectura lineal (regresión con freno) de
                         las granulosas, de los husos, del tacto y de la postura misma; con espigas pasadas por un filtro de `tau` ms
  2000 al azar           lo mismo con las fibras que le llegan a una Purkinje
  la capa entera         cuánto varía la media de todas las granulosas, frente a lo que variaría si cada una disparara por su cuenta
  pesos en sus topes     cuánto puede cambiar la entrada de una Purkinje entre llevar algo y no llevarlo (o el codo y los dedos a un lado
                         u otro de su mitad), con cada peso en 0 o en 1, y cuánto tiembla esa entrada

    PLANTILLA=... CEREBRO_GUIA=... ESCALA=0.1 DISPOSITIVO=gpu python p123_lectura.py NOMBRE [seg=90] [leccion=pasar] [cerca=0.25] [alfa=1] [solo=1]
"""
import os
import sys

import numpy as np

from p38_imitacion import DATOS

SEG = (('tronco', 4), ('hombro', 6), ('codo', 7), ('muneca', 8), ('dedos', 9))
POBS = ('cbl.VIII.D.granulo', 'ent.propio.D.cuerpo', 'ent.tacto.D.cuerpo', 'cbl.zonas.D.purkinje', 'cbl.zonas.D.nucleo')


def grabar(nombre, op):
    from p38_imitacion import preparar
    from cerebro.simulador import CICLO
    from entrenamiento.lecciones import LECCIONES
    cu, s = preparar('')
    c, r = cu.c, cu.c.red
    LECCIONES['recoger'].CERCA_Q = float(op.get('cerca', 0.25))
    pobs = [r.nombres.index(p) for p in POBS]
    ini = [int(r.pop_ini[p]) for p in pobs]
    T, B, J, tics, lec = [], [], [], [], [None]

    class Espigas:
        def muestra(self):
            t = c.t
            if c.gpu is not None:
                c.gpu.anillo_reciente([(t - CICLO + k) & (r.r_anillo - 1) for k in range(CICLO)])
            for k in range(CICLO):
                sl = (t - CICLO + k) & (r.r_anillo - 1)
                for b, p in enumerate(pobs):
                    x = r.anillo[sl, r.anillo_off[sl, p]:r.anillo_off[sl, p + 1]] - ini[b]
                    T.append(np.full(x.size, t - CICLO + k, np.int32))
                    B.append(np.full(x.size, b, np.int8))
                    J.append(x.astype(np.int32))
    errores = s._errores

    def _errores(*a):
        m = s.m
        tics.append(np.concatenate([[c.t, float(m.mano[1] is not None)], np.asarray(s._g_q[1], float), np.asarray(s.q_ejec[1], float), np.asarray(s.qc[1], float)]))
        return errores(*a)
    s._errores = _errores
    c.registros.append(Espigas())
    for ep in range(int(round(float(op.get('seg', 90)) / 15.0))):
        lec[0] = LECCIONES[op.get('leccion', 'pasar')](s.m, np.random.default_rng(300 + ep))
        lec[0].duracion_s = 15.0
        s.episodio(lec[0], float(op.get('alfa', 1)), entrenar=False)
    np.savez_compressed(os.path.join(DATOS, f'p123_{nombre}.npz'), t=np.concatenate(T), b=np.concatenate(B), j=np.concatenate(J), tics=np.array(tics),
                        n=[int(r.pop_n[p]) for p in pobs])


def traza(t, j, n, tics, tau):
    """Espigas de cada neurona pasadas por un filtro exponencial de tau ms, en cada tic (tics × neuronas)."""
    X = np.zeros((len(tics), n), np.float32)
    k = np.searchsorted(tics, t)                                  # el primer tic en el que ya se ve
    ok = k < len(tics)
    np.add.at(X, (k[ok], j[ok]), np.exp(-(tics[k[ok]] - t[ok]) / tau) / (tau * 1e-3))
    for i in range(1, len(tics)):
        d = tics[i] - tics[i - 1]
        X[i] += X[i - 1] * np.exp(-d / tau)
        X[i][X[i] < 1e-4] = 0.0                                   # sin restos diminutos, que hacen lentísimas las cuentas
    return X


def lee(X, Y, corte, frenos=(1e-3, 1e-2, 1e-1, 1.0)):
    """Regresión con freno (por el núcleo): correlación, en lo no visto, con el mejor freno."""
    A, B = X[:corte], X[corte:]
    m = A.mean(0)
    A, B = A - m, B - m
    ym = Y[:corte].mean(0)
    K = A @ A.T
    e = np.trace(K) / len(K)
    mejor = None
    for f in frenos:
        a = np.linalg.solve(K + f * e * np.eye(len(K)), Y[:corte] - ym)
        P = B @ (A.T @ a) + ym
        c = [np.corrcoef(P[:, i], Y[corte:, i])[0, 1] if Y[corte:, i].std() > 1e-6 and P[:, i].std() > 1e-9 else np.nan for i in range(Y.shape[1])]
        if mejor is None or np.nanmean(c) > np.nanmean(mejor):
            mejor = c
    return mejor


def analizar(nombre, op):
    z = np.load(os.path.join(DATOS, f'p123_{nombre}.npz'))
    tics = z['tics']
    ok = np.isfinite(tics[:, 2 + 6])                              # con el maestro llevando el brazo
    tt, lleva, g, q = tics[:, 0], tics[:, 1], tics[:, 2:12], tics[:, 12:22]
    t, b, j, n = z['t'], z['b'], z['j'], z['n']
    T = (tt[-1] - tt[0]) / 1000.0
    Y = np.column_stack([lleva] + [np.nan_to_num(g[:, i]) for _, i in SEG])
    noms = ['lleva'] + [s for s, _ in SEG]
    corte = int(ok.sum() * 0.7)
    print(f'{nombre}: {T:.0f} s, {ok.sum()} tics; lleva algo el {lleva.mean():.0%} del tiempo; ' + ', '.join(f'{p} {(b == i).sum() / n[i] / T:.2f} Hz' for i, p in enumerate(POBS)))
    print(f"   {'correlación en lo no visto':<44}" + ''.join(f'{x:>8}' for x in noms))
    fila = lambda que, c: print(f'   {que:<44}' + ''.join(f'{x:8.2f}' for x in c), flush=True)
    dq = np.gradient(q, axis=0)
    fila('la postura (sin más)', lee(np.column_stack([q, dq])[ok], Y[ok], corte))
    fila('la postura y si lleva algo', lee(np.column_stack([q, dq, lleva])[ok], Y[ok], corte))
    P = np.column_stack([q[:, [i for _, i in SEG]], lleva])
    fila('  y sus productos', lee(np.column_stack([P] + [P[:, [a]] * P[:, a:] for a in range(P.shape[1])])[ok], Y[ok], corte))
    for tau in [float(x) for x in op.get('tau', '50,150').split(',')]:
        G = traza(t[b == 0], j[b == 0], n[0], tt, tau)
        for i, que in ((1, 'husos'), (2, 'tacto')):
            fila(f'{que}, {tau:g} ms', lee(traza(t[b == i], j[b == i], n[i], tt, tau)[ok], Y[ok], corte))
        fila(f'granulosas, {tau:g} ms', lee(G[ok], Y[ok], corte))
        # cuánto de lo que hace la capa es ruido compartido: la media de la capa
        x = G[ok].mean(1)
        print(f'      la capa entera: {x.mean():.2f} Hz ± {x.std() / x.mean():.0%} (al azar sería ± {np.sqrt(1 / (x.mean() * n[0] * 2 * tau * 1e-3)):.0%})')
        rng = np.random.default_rng(0)
        for k in (2000,):
            fila('  2000 al azar', np.mean([lee(G[ok][:, rng.choice(n[0], k, replace=False)], Y[ok], corte) for _ in range(6)], 0))
        # hondura: cuánto puede cambiar la entrada de una Purkinje entre llevar y no llevar, con los pesos en sus topes
        a, c_ = G[ok][:corte], lleva[ok][:corte] > 0.5
        va, vc = G[ok][corte:], lleva[ok][corte:] > 0.5
        for que, sel, selv in (('lleva algo', c_, vc), ('codo por encima de su mitad', Y[ok][:corte, 3] > np.median(Y[ok][:, 3]), Y[ok][corte:, 3] > np.median(Y[ok][:, 3])),
                               ('dedos por encima de su mitad', Y[ok][:corte, 5] > np.median(Y[ok][:, 5]), Y[ok][corte:, 5] > np.median(Y[ok][:, 5]))):
            w = np.where(a[sel].mean(0) > a[~sel].mean(0), 0.0, 1.0)
            y = va @ w / n[0]
            print(f'      {que}: con los pesos en sus topes la entrada cambia de {y[~selv].mean():.3f} a {y[selv].mean():.3f} Hz ({2 * (y[~selv].mean() - y[selv].mean()) / (y[selv].mean() + y[~selv].mean()):+.0%}); '
                  f'temblor {np.hypot(y[selv].std(), y[~selv].std()) / np.sqrt(2) / y.mean():.0%}')


if __name__ == '__main__':
    nombre, op = sys.argv[1], dict(a.split('=', 1) for a in sys.argv[2:])
    if op.get('solo') != '1':
        grabar(nombre, op)
    analizar(nombre, op)
