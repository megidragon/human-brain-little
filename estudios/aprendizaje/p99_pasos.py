# -*- coding: utf-8 -*-
"""
El generador de pasos en el cerebro entero: ¿da pasos de pie, y calla sentado, tumbado o dormido?

    ESCALA=0.1 DISPOSITIVO=gpu GENOMA=nuevo CEREBRO_GUIA=... PLANTILLA=... python p99_pasos.py [seg=60]
"""
import sys

import numpy as np

from p38_imitacion import grupos, preparar
from p91_marcha_cerebro import JUNTAS, vivir

op = dict(x.split('=') for x in sys.argv[1:] if '=' in x)
SEG = float(op.get('seg', 60))


def main():
    from cerebro.genoma.salidas import SEGMENTOS
    from entrenamiento.sesion import PRESION_TONICA
    cu, s = preparar('')
    c, r, m = cu.c, cu.c.red, s.m
    c.aprendizaje = c.estructural = False
    G = grupos(r)
    sel = {}
    for h in 'ID':
        if f'med.marcha.{h}.centro' in r.nombres:
            a, b = r.rango(f'med.marcha.{h}.centro')
            sel[f'F{h}'], sel[f'E{h}'] = np.arange(a, (a + b) // 2), np.arange((a + b) // 2, b)
    for h in 'ID':
        for t in ('flexor', 'extensor'):
            sel[f'pm {t[0]}{h}'] = np.concatenate([G[f'pm_{j}_{t}_{h}'] for j in JUNTAS])
            sel[f'mo {t[0]}{h}'] = np.concatenate([G[f'moto_{j}_{t}_{h}'] for j in JUNTAS])
    todo = np.concatenate(list(sel.values()))
    tam = np.array([v.size for v in sel.values()])
    cortes = np.concatenate([[0], np.cumsum(tam)[:-1]])
    c.vigilar(todo)
    claves = list(sel)
    js = [SEGMENTOS.index(j) for j in JUNTAS]
    for cond in op.get('conds', 'de pie,tumbado,de pie y dormido').split(','):
        c.sueno.fija = 3.0 if 'dormido' in cond else PRESION_TONICA
        m._decidir_postura = lambda: None
        m.libre = lambda x, z: True
        m.colocar(20.0, 34.0, 0.0)
        if cond == 'tumbado':
            orig = m.observar

            def observar():
                o = orig()
                o['postura'] = dict(tipo='tumbado', respaldo=False)
                o['tacto'] = [t for t in (o.get('tacto') or []) if t.get('parte') != 'pie']
                return o
            m.observar = observar
        av, Q, C = [0.0], [], []

        def despues(t, accion, andado):
            av[0] += andado
            Q.append(np.stack([cu.esqueleto.q[l] for l in 'ID'])[:, js].copy())
            C.append(np.add.reduceat(c.cuentas(todo).astype(np.int64), cortes))
        vivir(cu, m, SEG, None, despues)
        if cond == 'tumbado':
            m.observar = orig
        hz = np.diff(np.array(C)[200:], axis=0) / tam / 0.05
        Q = np.array(Q)[200:]
        print(f'\n== {cond}: {av[0] * 60 / SEG:+.1f} m/min   articulaciones, desviación ' + ' '.join(f'{x:.2f}' for x in Q.std(0).mean(0)))
        print('   Hz  ' + '  '.join(f'{k} {v:.1f}' for k, v in zip(claves, hz.mean(0))))
        i = {k: n for n, k in enumerate(claves)}
        if 'FI' in i:
            z = hz - hz.mean(0)
            x = z[:, i['FI']] - z[:, i['EI']]
            f = np.abs(np.fft.rfft(x)) ** 2
            fr = np.fft.rfftfreq(len(x), 0.05)
            k = (fr > 0.2)
            cc = np.corrcoef(hz.T)
            print(f'   ritmo {fr[k][np.argmax(f[k])]:.2f} Hz   r(F izq, E izq) {cc[i["FI"], i["EI"]]:+.2f}   r(F izq, F der) {cc[i["FI"], i["FD"]]:+.2f}   '
                  f'r(F izq, E der) {cc[i["FI"], i["ED"]]:+.2f}   r(F izq, premotoras f) {cc[i["FI"], i["pm fI"]]:+.2f}   r(F izq, moto f) {cc[i["FI"], i["mo fI"]]:+.2f}', flush=True)


if __name__ == '__main__':
    main()
