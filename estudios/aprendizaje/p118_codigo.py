# -*- coding: utf-8 -*-
"""P118. ¿Qué puede llegar a aprender una Purkinje con las fibras paralelas que tiene?

El maestro lleva las piernas (α = 1, sin aprender) y se apuntan todas las espigas de las granulosas que ven las microzonas de un
lado.  Después, sin cerebro, unas Purkinje virtuales (2000 fibras cada una, en la proporción de las de verdad) aprenden con la
regla con signo y una trepadora ideal, que dispara con el momento del paso.  Dice, en tramos que no han visto:

  hondura   cuánto oscila la entrada de la Purkinje con el paso, en proporción a la media (1: del todo a nada)
  ruido     lo que se aparta de esa oscilación (en ventanas de 50 ms), en la misma proporción
  tope      lo mismo con los pesos puestos a mano: 1 en las fibras que disparan en su mitad del ciclo y 0 en las demás

    PLANTILLA=... CEREBRO_GUIA=... ESCALA=0.1 DISPOSITIVO=gpu python p118_codigo.py NOMBRE [seg=60] [solo=1: con lo ya grabado]
"""
import os
import sys

import numpy as np

from p38_imitacion import DATOS

LOBULOS = (('ant', 1000), ('VIII', 400), ('VI', 300), ('crusI', 300))


def grabar(nombre, seg):
    from p38_imitacion import preparar
    from cerebro.simulador import CICLO
    from entrenamiento.lecciones import LECCIONES
    from entrenamiento.maestro import T_PASO
    cu, s = preparar('')
    c, r = cu.c, cu.c.red
    pobs = [r.nombres.index(f'cbl.{b}.I.granulo') for b, _ in LOBULOS]
    ini = [int(r.pop_ini[p]) for p in pobs]
    T, B, J, fases = [], [], [], []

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
    lec, paso0 = [None], cu.paso

    def paso(obs):
        fases.append((c.t, lec[0].maestro.fase))
        return paso0(obs)
    cu.paso = paso
    c.registros.append(Espigas())
    for ep in range(int(round(seg / 12.0))):
        lec[0] = LECCIONES['pasos'](s.m, np.random.default_rng(300 + ep))
        lec[0].duracion_s = 12.0
        s.episodio(lec[0], 1.0, entrenar=False)
    f = np.array(fases, float)
    f[:, 1] = np.where(np.abs((np.diff(f[:, 1], prepend=f[0, 1]) % 1.0) - 0.05 / T_PASO) < 1e-6, f[:, 1], np.nan)
    np.savez_compressed(os.path.join(DATOS, f'p118_{nombre}.npz'), t=np.concatenate(T), b=np.concatenate(B), j=np.concatenate(J), fases=f,
                        n=[int(r.pop_n[p]) for p in pobs])


def analizar(nombre, op):
    z = np.load(os.path.join(DATOS, f'p118_{nombre}.npz'))
    t0, fases = int(z['fases'][0, 0]), z['fases']
    t, T = z['t'] - t0, int(fases[-1, 0]) + 50 - t0
    # fase del maestro en cada ms (nan si no da pasos)
    f = np.full(T, np.nan)
    for (a, x), (_, sig) in zip(fases[:-1], fases[1:]):
        if np.isfinite(x) and np.isfinite(sig):
            f[int(a) - t0:int(a) - t0 + 50] = x + np.arange(50) / 50.0 * 0.0625
    f %= 1.0
    corte = int(T * 0.75)
    base = np.concatenate([[0], np.cumsum(z['n'])])
    g = base[z['b']] + z['j']
    ok = (t >= 0) & (t < T)
    t, g = t[ok], g[ok]
    print(f"{nombre}: {T / 1000:.0f} s, {np.isfinite(f).mean():.0%} dando pasos; granulosas: " +
          ', '.join(f'{b} {(z["b"] == i).sum() / z["n"][i] / T * 1000:.2f} Hz' for i, (b, _) in enumerate(LOBULOS)))
    # golpes de la capa: variación en 10 ms, en veces la del azar; y hondura y momento de la capa entera
    for i, (b, _) in enumerate(LOBULOS):
        x = np.bincount(t[(g >= base[i]) & (g < base[i + 1])] // 10, minlength=T // 10).astype(float)
        fx = f[::10][:len(x)]
        v = np.isfinite(fx)
        h = [2 * abs((x[v] * np.exp(-2j * np.pi * k * fx[v])).mean()) / x[v].mean() for k in (1, 2)]
        print(f'   {b:<6} golpes {x.std() / np.sqrt(x.mean()):5.1f}   la capa entera oscila {h[0]:.2f} (al doble de ritmo, {h[1]:.2f})')
    rng = np.random.default_rng(1)
    PC = int(op.get('pc', 24))
    fib = [np.concatenate([base[i] + rng.choice(z['n'][i], k, replace=False) for i, (_, k) in enumerate(LOBULOS)]) for _ in range(PC)]
    orden = np.lexsort((t, g))
    ts, gs = t[orden], g[orden]
    a, b_ = np.searchsorted(gs, np.arange(base[-1])), np.searchsorted(gs, np.arange(base[-1]), side='right')
    fina = np.isfinite(f)

    def mira(pesos):
        """hondura del primer armónico y ruido, en el último cuarto"""
        H, R = [], []
        for w, ff in zip(pesos, fib):
            x = np.zeros(T)
            for wi, gi in zip(w, ff):
                np.add.at(x, ts[a[gi]:b_[gi]], wi)
            y = np.convolve(x, np.exp(-np.arange(200) / 30.0) / 30.0)[:T]
            v = np.arange(T) >= corte
            v &= fina
            m, e = y[v].mean(), np.exp(-2j * np.pi * f[v])
            h = 2 * (y[v] * e).mean() / m
            H.append(h)
            pred = m * (1 + (h * np.conj(e)).real)
            h2 = 2 * (y[v] * e ** 2).mean() / m
            pred += m * (h2 * np.conj(e) ** 2).real
            R.append((y[v] - pred).std() / m)
        H = np.array(H)
        return abs(H.mean()), np.degrees(np.angle(H.mean())), np.mean(R), abs(H).mean()
    u = [np.full(2000, 0.5) for _ in range(PC)]
    h, an, ru, hi = mira(u)
    print(f'   pesos iguales:  hondura {h:.2f} a {an:+.0f}°   ruido {ru:.2f}')
    phi0 = float(op.get('momento', 0.25))
    # tope: 1 en las fibras de su mitad del ciclo
    top = []
    for ff in fib:
        w = np.empty(2000)
        for i, gi in enumerate(ff):
            tt = ts[a[gi]:b_[gi]]
            tt = tt[tt < corte]
            c = np.cos(2 * np.pi * (f[tt[fina[tt]]] - phi0)).sum() if tt.size else 0.0
            w[i] = 1.0 if c < 0 else 0.0 if c > 0 else 0.5
        top.append(w)
    h, an, ru, hi = mira(top)
    print(f'   tope:           hondura {h:.2f} a {an:+.0f}°   ruido {ru:.2f}')
    for eta in [float(x) for x in op.get('eta', '0.04,0.12').split(',')]:
        for L, tau in [tuple(float(y) for y in x.split(':')) for x in op.get('plazo', '80:50,220:50').split(',')]:
            W = []
            for ff in fib:
                hz = np.where(fina, float(op.get('base', 1.0)) + float(op.get('amp', 6.0)) * np.array([1.0, -1.0])[:, None] * np.cos(2 * np.pi * (np.nan_to_num(f) - phi0)), 1.0)
                cf = rng.random((2, T)) < np.maximum(hz, 0.0) * 1e-3
                d = cf[0].astype(float) - cf[1]
                k = np.exp(-1.0 / tau)
                tr = np.empty(T)
                ac = 0.0
                for i in range(T):
                    ac = ac * k + d[i]
                    tr[i] = ac
                w = np.full(2000, 0.5)
                for i, gi in enumerate(ff):
                    tt = ts[a[gi]:b_[gi]]
                    tt = tt[tt < corte - L].astype(int) + int(L)
                    for _ in range(int(op.get('vueltas', 2))):
                        for y in tr[tt]:
                            w[i] = min(1.0, max(0.0, w[i] - eta * y))
                W.append(w)
            h, an, ru, hi = mira(W)
            print(f'   aprendido, eta {eta:g}, plazo {L:.0f}/{tau:.0f} ({corte / 60000 * int(op.get("vueltas", 2)):.1f} min): hondura {h:.2f} a {an:+.0f}°   ruido {ru:.2f}   pesos {np.std(W):.2f}')


if __name__ == '__main__':
    op = dict(x.split('=', 1) for x in sys.argv[2:])
    if op.get('solo') != '1':
        grabar(sys.argv[1], float(op.get('seg', 60)))
    analizar(sys.argv[1], op)
