# -*- coding: utf-8 -*-
"""
¿Anda el cuerpo si el ritmo de la marcha se pone a mano en un punto de la vía motora?

El cerebro entero con el cuerpo suelto en un prado, sin maestro ni premio, y con la homeostasis parada.  Se suma una
corriente que sigue el ritmo de la marcha (dos tiempos, flexores y extensores alternos, las piernas en contrafase) a
las neuronas de cada músculo de la pierna, con las fuerzas que encontró p90_marcha_cuerpo.py para ese ritmo:
  nada       sin tocar
  corteza    en la salida de M1 (lo que tendría que aprender a hacer la corteza)
  medula     en la capa premotora de la médula (donde un recién nacido tiene el generador de la marcha)
Se mide lo que anda, cuánto se mueve cada articulación y cuánto de ese movimiento sigue el ritmo.

    ESCALA=0.1 DISPOSITIVO=gpu GENOMA=nuevo python p91_marcha_cerebro.py [seg=40] [planes=nada,corteza:10,...]
"""
import math
import sys
import time

import numpy as np

from p38_imitacion import grupos, preparar

op = dict(x.split('=') for x in sys.argv[1:] if '=' in x)
SEG, PERIODO = float(op.get('seg', 40)), float(op.get('periodo', 1.0))
JUNTAS = ('cadera', 'rodilla', 'tobillo')


def fuerzas():
    """Del ritmo que anda en p90: [articulación, flexor/extensor] -> (parte rítmica, parte fija), de 0 a 1."""
    p = np.load('datos/p90_ritmo.npy')
    return p[:6].reshape(3, 2), p[6:12].reshape(3, 2)


class Corriente:
    """Suma corriente a grupos de neuronas (la del arranque más la que toque)."""

    def __init__(self, c):
        self.c, self.r = c, c.red
        c.cfg.update(eta_e=0.0, eta_i=0.0, eta_gr=0.0)
        c.al_dia('ibias')
        self.base = self.r.ibias.copy()

    def poner(self, pares):
        self.r.ibias[:] = self.base
        for idx, I in pares:
            self.r.ibias[idx] = self.base[idx] + I
        self.c.a_la_tarjeta('ibias')


def vivir(cu, m, seg, antes=None, despues=None):
    """El cuerpo suelto `seg` segundos en el mundo m.  antes(t), despues(t, accion, andado)."""
    for i in range(int(seg / 0.05)):
        t = i * 0.05
        if antes:
            antes(t)
        accion = cu.paso(m.observar())
        m.tras_accion(accion)
        cab = accion['cabeza']
        q = np.stack([cu.esqueleto.q[l] for l in 'ID'])
        m.paso(q, np.array([cab['giro'], cab['cabeceo'], cab['ladeo']]))
        if despues:
            despues(t, accion, m.v * 0.05)


def main():
    from cerebro.genoma.salidas import SEGMENTOS
    from entrenamiento.sesion import PRESION_TONICA
    cu, s = preparar('')
    c, r, m = cu.c, cu.c.red, s.m
    c.aprendizaje = c.estructural = False
    c.sueno.fija = PRESION_TONICA
    m.libre = lambda x, z: True                             # campo abierto
    G = grupos(r)
    vig = {f'{g}_{j}_{tipo}_{h}': G[f'{g}_{j}_{tipo}_{h}'] for g in ('pm', 'moto') for j in JUNTAS for tipo in ('flexor', 'extensor') for h in 'ID'}
    vig.update({f'et_{j}_{tipo}_{h}': G[f"et_{tipo[:4] if tipo == 'flexor' else 'ext'}_{j}_{h}"] for j in JUNTAS for tipo in ('flexor', 'extensor') for h in 'ID'})
    todo = np.concatenate(list(vig.values()))
    tam = np.array([v.size for v in vig.values()])
    cortes = np.concatenate([[0], np.cumsum(tam)[:-1]])
    claves = list(vig)
    c.vigilar(todo)
    cor = Corriente(c)
    a, b = fuerzas()
    js = [SEGMENTOS.index(j) for j in JUNTAS]
    planes = op.get('planes', 'nada,corteza:10,corteza:20,corteza:40,medula:5,medula:10,medula:20').split(',')
    print(f'neuronas por grupo: M1 {vig["et_cadera_flexor_I"].size}, premotoras {vig["pm_cadera_flexor_I"].size}, motoneuronas {vig["moto_cadera_flexor_I"].size}')
    for plan in planes:
        donde, _, amp = plan.partition(':')
        amp = float(amp or 0)
        m.colocar(20.0, 34.0, 0.0)
        Q, C, av = [], [], [0.0]

        def antes(t):
            if donde == 'nada':
                return
            pares = []
            for l, lado in enumerate('ID'):
                x = math.sin(2 * math.pi * (t / PERIODO + 0.5 * l))
                for k, j in enumerate(JUNTAS):
                    for e, tipo in enumerate(('flexor', 'extensor')):
                        g = b[k, e] + a[k, e] * max(x if e == 0 else -x, 0.0)
                        if donde == 'corteza':                  # la corteza manda el lado contrario
                            pares.append((vig[f'et_{j}_{tipo}_{"DI"[l]}'], amp * g))
                        else:
                            pares.append((vig[f'pm_{j}_{tipo}_{lado}'], amp * g))
            cor.poner(pares)

        def despues(t, accion, andado):
            av[0] += andado
            Q.append(np.stack([cu.esqueleto.q[l] for l in 'ID'])[:, js].copy())
            C.append(np.add.reduceat(c.cuentas(todo).astype(np.int64), cortes))
        t0 = time.time()
        vivir(cu, m, SEG, antes, despues)
        cor.poner([])
        Q, C = np.array(Q)[100:], np.array(C)[100:]             # sin los 5 primeros segundos
        t = np.arange(len(Q)) * 0.05
        w = np.stack([np.ones_like(t), np.sin(2 * np.pi * t / PERIODO), np.cos(2 * np.pi * t / PERIODO)], 1)

        def ritmo(y):                                           # parte de la varianza que sigue el ritmo, y su amplitud
            k, *_ = np.linalg.lstsq(w, y, rcond=None)
            return 1 - ((y - w @ k) ** 2).sum(0) / np.maximum(((y - y.mean(0)) ** 2).sum(0), 1e-12), np.hypot(k[1], k[2])
        r2, am = ritmo(Q.reshape(len(Q), -1))
        hz = np.diff(C, axis=0) / tam / 0.05
        w = w[1:]
        hr2, ha = ritmo(hz)
        sel = lambda p: [i for i, k in enumerate(claves) if k.startswith(p)]
        print(f'\n== {plan}: {av[0] * 60 / SEG:+.2f} m/min  ({time.time() - t0:.0f} s)')
        print('   ángulo cadera/rodilla/tobillo: desviación ' + ' '.join(f'{x:.3f}' for x in Q.std(0).mean(0))
              + '   amplitud del ritmo ' + ' '.join(f'{x:.3f}' for x in am.reshape(2, 3).mean(0))
              + '   varianza que sigue el ritmo ' + ' '.join(f'{100 * x:.0f} %' for x in r2.reshape(2, 3).mean(0)))
        print('   tasa media -> amplitud del ritmo (Hz):  ' + '   '.join(
            f'{n} {hz[:, sel(p)].mean():.1f} -> {ha[sel(p)].mean():.2f}' for n, p in (('M1', 'et_'), ('premotoras', 'pm_'), ('motoneuronas', 'moto_'))), flush=True)


if __name__ == '__main__':
    main()
