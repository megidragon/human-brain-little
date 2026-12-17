# -*- coding: utf-8 -*-
"""Qué precede al movimiento de la mano (causa 4), sin premio.

    [ESCALA=0.1 DISPOSITIVO=gpu P7=... P15=...] python p15_precede.py SALIDA [minutos=6]

Graba cada 50 ms la subida de cada mano y la tasa de las estaciones de la vía motora de los dos lados.  Un
«movimiento» es cada vez que la mano derecha supera su percentil 90 del último minuto (el criterio del
operante).  Dice, para cada estación del lado que mueve esa mano, su tasa alrededor del movimiento en
desviaciones típicas, y la correlación de la subida de la mano con la tasa en ventanas de 250 ms."""
import collections
import os
import sys

import numpy as np

import comun
from comun import DATOS, cerebro, guardar, sinapsis

sys.path.insert(0, comun.RAIZ)
from entrenamiento.operante import DT_MS, MINIMO, PERCENTIL, VENTANA_S, medida, observacion

ESTACIONES = [('moto_hombro_flexor_D', 'motoneuronas del flexor del hombro derecho'),
              ('moto_codo_flexor_D', 'motoneuronas del flexor del codo derecho'),
              ('moto_codo_extensor_D', 'motoneuronas del extensor del codo derecho'),
              ('m1_et_brazo_I', 'M1 izquierda, las que proyectan a esos flexores'),
              ('m1_et_I', 'M1 izquierda, toda la salida'), ('m1_l23_I', 'M1 izquierda, capas 2-3'),
              ('vl_I', 'tálamo motor izquierdo'), ('gpi_I', 'pálido interno izquierdo'),
              ('put_d1_I', 'putamen izquierdo, vía directa'), ('put_d2_I', 'putamen izquierdo, vía indirecta'),
              ('m1_et_D', 'M1 derecha, toda la salida (control)')]


def grupos_de(c):
    r = c.red
    c.al_dia()
    g = {}

    def pob(clave, nombre, grupo=None):
        a, b = r.rango(nombre, grupo)
        g[clave] = np.arange(a, b)

    def proyectan(origen, destino, grupos_d):
        dst = np.concatenate([np.arange(*r.rango(destino, x)) for x in grupos_d])
        out = set()
        for q in range(r.n_proy):
            if r.nombres[int(r.pr_src[q])] != origen or r.nombres[int(r.pr_dst[q])] != destino:
                continue
            clave, _, _ = sinapsis(c, q)
            s, j = clave // r.N, clave % r.N
            out.update((r.pop_ini[int(r.pr_src[q])] + s[np.isin(j, dst)]).tolist())
        return np.array(sorted(out), np.int64)

    for h in 'ID':
        otro = 'D' if h == 'I' else 'I'
        pob(f'm1_et_{h}', f'ctx.m1.{h}.L5_ET')
        via = f'med.premotora.{otro}.glu' if f'med.premotora.{otro}.glu' in r.idx else f'sal.medular.{otro}.motoneuronas'
        g[f'm1_et_brazo_{h}'] = proyectan(f'ctx.m1.{h}.L5_ET', via, ('hombro_flexor', 'codo_flexor'))
        if 'premotora' in via:
            g[f'm1_et_ext_{h}'] = proyectan(f'ctx.m1.{h}.L5_ET', via, ('hombro_extensor', 'codo_extensor'))
            for m in ('hombro_flexor', 'codo_flexor', 'hombro_extensor', 'codo_extensor'):
                pob(f'pm_{m}_{otro}', via, m)
        pob(f'm1_l23_{h}', f'ctx.m1.{h}.L23_IT')
        pob(f'put_d1_{h}', f'gb.putamen.{h}.dMSN')
        pob(f'put_d2_{h}', f'gb.putamen.{h}.iMSN')
        pob(f'gpi_{h}', f'gb.gpi.{h}.GABA')
        pob(f'vl_{h}', f'tal.vl.{h}.TC')
        for m in ('hombro_flexor', 'hombro_extensor', 'codo_flexor', 'codo_extensor'):
            pob(f'moto_{m}_{h}', f'sal.medular.{h}.motoneuronas', m)
    return g


def analizar(X, claves, dt, out, texto=print):
    col = {k: i + 2 for i, k in enumerate(claves)}
    s = 1000.0 / dt
    x = X[:, 0]
    hist = collections.deque(maxlen=int(VENTANA_S * s))
    ev, previo, umbral = [], 0.0, MINIMO
    for k in range(x.size):
        if len(hist) > 200:
            umbral = max(MINIMO, float(np.percentile(hist, PERCENTIL)))
        hist.append(x[k])
        if x[k] > umbral and previo <= umbral and k > 60 * s:
            ev.append(k)
        previo = x[k]
    ev = np.array([e for e in ev if e > 20 and e < x.size - 10])
    v = int(0.25 * s)
    nv = x.size // v
    xv = x[:nv * v].reshape(nv, v).mean(1)
    texto(f'{ev.size} movimientos en {x.size / s / 60:.0f} min; subida media de la mano {x.mean():+.4f}, d.t. {x.std():.4f}')
    texto(f"{'estación':52s} {'n':>5s} {'Hz':>6s} {'0,5-0,2 s antes':>16s} {'últimos 0,2 s':>14s} {'0,3 s después':>14s} {'corr.':>6s}")
    out['movimientos'] = int(ev.size)
    out['estaciones'] = {}
    for clave, nombre in ESTACIONES:
        y = X[:, col[clave]]
        mu, sd = y.mean(), y.std()
        n_ev = max(1, ev.size)

        def z(a, b):
            m = np.mean([y[e + a:e + b].mean() for e in ev]) if ev.size else mu
            return (m - mu) / (sd / np.sqrt((b - a) * n_ev)) if sd > 0 else 0.0
        yv = y[:nv * v].reshape(nv, v).mean(1)
        r = float(np.corrcoef(xv, yv)[0, 1]) if yv.std() > 0 else 0.0
        e = dict(hz=float(mu), antes=float(z(-10, -4)), justo=float(z(-4, 0)), despues=float(z(0, 6)), corr=r)
        out['estaciones'][clave] = e
        texto(f"{nombre:52s} {int(out['tam'][clave]):5d} {mu:6.2f} {e['antes']:+16.1f} {e['justo']:+14.1f} {e['despues']:+14.1f} {r:+6.2f}")


def main():
    salida = sys.argv[1]
    minutos = float(sys.argv[2]) if len(sys.argv) > 2 else 6.0
    from cerebro.interfaz import Cuerpo
    comun.preparar_cuerpo()
    c = cerebro(hilos=int(os.environ.get('HILOS', '6')))
    g = grupos_de(c)
    claves = sorted(g)
    c.vigilar(np.concatenate([g[k] for k in claves]))
    cu = Cuerpo(c, dt_ms=DT_MS, fisiologia=False, compresion=72.0, deglucion='refleja', detalle='minimo')
    c.q.plast = 2.0
    c.sueno.fija = 0.0
    for _ in range(400):
        cu.paso(observacion(0.0))
    n = int(minutos * 60000 / DT_MS)
    X = np.zeros((n, 2 + len(claves)), np.float32)
    prev = {k: c.cuentas(g[k]).sum() for k in claves}
    for k in range(n):
        accion = cu.paso(observacion(0.0, k * DT_MS / 1000.0))
        X[k, 0], X[k, 1] = medida(accion, 'mano')
        for i, nom in enumerate(claves):
            s = c.cuentas(g[nom]).sum()
            X[k, 2 + i] = (s - prev[nom]) / (max(1, g[nom].size) * DT_MS * 1e-3)
            prev[nom] = s
    out = dict(tam={k: int(g[k].size) for k in claves}, etiqueta=comun.ETIQUETA, escala=comun.ESCALA)
    np.savez_compressed(os.path.join(DATOS, salida + '.npz'), X=X, claves=np.array(claves), dt=DT_MS)
    print(salida, comun.ETIQUETA, comun.ESCALA)
    analizar(X, claves, DT_MS, out)
    guardar(salida, out)


if __name__ == '__main__':
    main()
