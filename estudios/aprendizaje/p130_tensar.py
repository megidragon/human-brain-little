# -*- coding: utf-8 -*-
"""P130. ¿Puede el cerebro tensar a la vez los dos músculos de una articulación, si se le pide?

P129 dice que una cabeza se sostiene tensando el flexor y el extensor a la vez, y que con lo que tarda la vía del cerebelo no se sostiene
corrigiendo.  Aquí se le ponen a mano los pesos de las fibras paralelas de las microzonas del cuello, en proporción a su tope, como si ya hubiera
aprendido a pedirlo, y se mira cuánto se tensa cada músculo y qué saca en el examen de «cabeza».  Con las fibras a 0 la Purkinje calla, el núcleo se
suelta y la microzona manda todo lo que puede; a 1, lo contrario.

    CEREBRO_GUIA=... python p130_tensar.py PLANTILLA [seg=20] [pares=como:como,0.5:0.5,0:0,…] [semilla=101] [salida=NOMBRE] [cambia=via*:0.5|via*:2] [fresco=1] [parte=cuello|tronco|dedos_mano|codo…] [leccion=agarrar]

`pares`: flexor:extensor.  «como» es dejarlo como está.  `cambia`: por cuánto se multiplican los pesos de las proyecciones de una vía.
`parte`: qué articulación.  `leccion`: la suya, si no es «cabeza» o «tronco».  `fresco`: el cuerpo no se cansa ni se queda sin aliento (p137_aliento.py): así se ve solo lo que manda el cerebro.
"""
import fnmatch
import json
import math
import os
import sys

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(AQUI)))


def fibras(c, musculo):
    """Las sinapsis de las fibras paralelas de la microzona de un músculo, de los dos lados: [(posiciones, tope)]."""
    from cerebro.registro import _ocupadas
    r, out = c.red, []
    c.al_dia('syn_tgt', 'syn_cnt')
    for h in 'ID':
        a, b = r.rango(f'cbl.zonas.{h}.purkinje', musculo)
        for q, pr in enumerate(r.proys):
            if pr.regla.startswith('cerebelo') and pr.destino == f'cbl.zonas.{h}.purkinje':
                k = _ocupadas(r, q)
                k = k[(r.syn_tgt[k] >= a) & (r.syn_tgt[k] < b)]
                if k.size:
                    out.append((k, float(r.pr_wmax[q])))
    return out


def cambiar(c, que):
    """Multiplica los pesos de unas vías: «recurrencia*:0|rubroespinal*:1.5», o por sus dos extremos: «pon.np.*>cbl.VIII.*:0»."""
    from cerebro.registro import _ocupadas
    r = c.red
    c.al_dia('syn_tgt', 'syn_cnt', 'syn_w')
    for via, _, f in (x.rpartition(':') for x in que.split('|')):
        de, hay, a = via.partition('>')
        suyas = [q for q, pr in enumerate(r.proys)
                 if (fnmatch.fnmatchcase(pr.origen, de) and fnmatch.fnmatchcase(pr.destino, a) if hay else fnmatch.fnmatchcase(pr.via or '', via))]
        for q in suyas:
            r.syn_w[_ocupadas(r, q)] *= np.float32(float(f))
        print(f'{via}: {len(suyas)} proyecciones por {f}', flush=True)
    c.a_la_tarjeta('syn_w')


def refrescar(cu):
    """Ni cansancio, ni falta de azúcar, ni de aire."""
    me = cu.medio
    for h in 'ID':
        me.fatiga[h][:] = 0.0
    me.glucosa, me.o2, me.co2 = 0.9, 0.98, 1.0


def main():
    plantilla, op = sys.argv[1], dict(a.split('=', 1) for a in sys.argv[2:])
    from cerebro.interfaz import Cuerpo
    from cerebro.interfaz.__main__ import cerebro_adulto
    from entrenamiento.fisica.alumnos import Cerebro
    from entrenamiento.fisica.examen import vivir
    seg, semilla = float(op.get('seg', 20)), int(op.get('semilla', 101))
    pares = [p.split(':') for p in op.get('pares', 'como:como,0.5:0.5,0.25:0.25,0:0,1:1,0:1,1:0').split(',')]
    c = cerebro_adulto(carpeta=plantilla, dispositivo=op.get('dispositivo', 'gpu'))
    cu = Cuerpo(c, dt_ms=20, fisiologia=True, compresion=72.0, deglucion='refleja', detalle='minimo')
    r, al = c.red, Cerebro(cu)
    if op.get('cambia'):
        cambiar(c, op['cambia'])
    parte = op.get('parte', 'cuello')
    leccion = op.get('leccion', 'tronco' if parte == 'tronco' else 'cabeza')
    zonas = [fibras(c, f'{parte}_flexor'), fibras(c, f'{parte}_extensor')]
    c.al_dia('syn_w')
    antes = [[r.syn_w[k].copy() for k, _ in z] for z in zonas]
    print('peso medio de las fibras, en veces su tope:', [round(float(np.mean(np.concatenate([w / t for w, (_, t) in zip(a, z)]))), 3) for a, z in zip(antes, zonas)], flush=True)
    filas = []
    for par in pares:
        c.al_dia('syn_w')
        for f, z, a in zip(par, zonas, antes):
            for (k, tope), w in zip(z, a):
                r.syn_w[k] = w if f == 'como' else np.float32(float(f) * tope)
        c.a_la_tarjeta('syn_w')
        orden = []

        def apunta(m, le, accion, alfa):
            if op.get('fresco'):
                refrescar(cu)
            if m.t > 3.0:
                orden.append([accion['articulaciones'][f'{parte}_{h}'][k] for h in 'ID' for k in ('flexor', 'extensor')] + [m.medidas['tronco' if leccion == 'tronco' else 'cabeza']['adelante'] if leccion in ('tronco', 'cabeza') else math.degrees(m.q[f'{parte}_D'])])
        al.empezar()
        with al.sin_aprender():
            res = vivir(leccion, al, 0.0, semilla, None, segundos=seg, apuntes=apunta)
        x = np.array(orden)
        fila = dict(pesos=':'.join(par), nota=res['nota'], flexor=round(float(x[:, [0, 2]].mean()), 3), extensor=round(float(x[:, [1, 3]].mean()), 3),
                    flexor_de=round(float(x[:, [0, 2]].std()), 3), extensor_de=round(float(x[:, [1, 3]].std()), 3), adelante=round(float(x[:, 4].mean()), 1))
        fila.update({k: v for k, v in res.items() if k not in fila and k not in ('derecha', 'adelante_grados')})
        filas.append(fila)
        print('  '.join(f'{k}={v}' for k, v in fila.items()), flush=True)
    if op.get('salida'):
        with open(os.path.join(AQUI, 'datos', f'p130_{op["salida"]}.json'), 'w', encoding='utf-8') as f:
            json.dump(filas, f, ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
