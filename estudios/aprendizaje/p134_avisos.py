# -*- coding: utf-8 -*-
"""P134. ¿Avisa la oliva en bloque cuando hay un error, y solo entonces?

La regla que enseña a tensar dos músculos a la vez (Cerebro.activar_memoria, coac_cb) distingue el aviso de un error de la descarga de fondo porque
el aviso llega en bloque: la oliva de ese músculo pasa de `bloque_cb` veces la de fondo.  Aquí se mira si es así en un cerebro de verdad, mientras
practica una lección con el maestro y sin aprender nada:

    par > 0, par < 0   el maestro tiene cogida la articulación, y su par va hacia el lado del flexor o hacia el del extensor
    recién suelto      los 0,2 s siguientes, en los que el último aviso todavía se apaga
    suelto             nadie la toca: ahí un aviso es falso, y con la regla nueva cada aviso falso tensa los dos músculos

Se cuenta para varios `bloque_cb` a la vez (VECES).  De los músculos que la lección no enseña se cuenta cuánto avisan en total: con una correa que no deja que nada se mueva, el temblor propio parece un
error (alumnos.Cerebro, correa_callada).

    CEREBRO_GUIA=... CEREBRO_MEMORIA="...,homeo_oliva=0,coac_cb=0.33" python p134_avisos.py PLANTILLA [leccion=cabeza] [seg=60] [correa=callada] [salida=NOMBRE]
"""
import json
import os
import sys

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(AQUI)))
VECES = (2.5, 4.0, 6.0)


def main():
    plantilla, op = sys.argv[1], dict(a.split('=', 1) for a in sys.argv[2:])
    from cerebro.interfaz import Cuerpo
    from cerebro.interfaz.__main__ import cerebro_adulto
    from entrenamiento.ayuda import Ayuda
    from entrenamiento.fisica.alumnos import Cerebro
    from entrenamiento.fisica.examen import vivir
    leccion, seg = op.get('leccion', 'cabeza'), float(op.get('seg', 60))
    c = cerebro_adulto(carpeta=plantilla, dispositivo=op.get('dispositivo', 'gpu'))
    if c._olivas is None:
        raise SystemExit('hace falta la regla nueva: CEREBRO_MEMORIA="...,coac_cb=0.33", y una plantilla sin memoria propia')
    al = Cerebro(Cuerpo(c, dt_ms=20, fisiologia=True, compresion=72.0, deglucion='refleja', detalle='minimo'), op.get('correa') == 'callada')
    r, o, ayuda, filas = c.red, c._olivas, Ayuda(dt=0.02), []
    quien = [(r.nombres[p].split('.')[2], g[0]) for p in sorted({int(r.pr_src[q]) for q in o['contra']}) for g in r.grupos[r.nombres[p]]]

    def cuanta(le, m):
        if m.empieza:
            ayuda.soltar()
        return ayuda.paso(le.lejos(m))[0]

    def apunta(m, le, accion, alfa):
        filas.append((alfa > 0, {a: m.par.get(a, 0.0) for a in le.aprende}, o['hz'].copy(), max(o['fondo'], 0.5)))
        apunta.aprende = le.aprende
    al.empezar()
    with al.sin_aprender():
        vivir(leccion, al, cuanta, int(op.get('semilla', 1000001)), None, segundos=seg, apuntes=apunta)
    lleva, hz = np.array([f[0] for f in filas]), np.array([f[2] for f in filas])
    veces = hz / np.array([f[3] for f in filas])[:, None]
    hace = np.arange(lleva.size) - np.maximum.accumulate(np.where(lleva, np.arange(lleva.size), -99))
    print(f"{leccion}, {seg:g} s: el maestro ayuda el {lleva.mean():.0%} del tiempo; descarga de fondo {o['fondo']:.2f} Hz.  Cuánto tiempo avisa con "
          f"bloque_cb = {', '.join(f'{v:g}' for v in VECES)}", flush=True)
    sale, suyos = [], set()
    for a in apunta.aprende:
        par = np.array([f[1][a] for f in filas])
        for sentido in ('flexor', 'extensor'):
            for k, (lado, g) in enumerate(quien):
                if g != f'{a.rsplit("_", 1)[0] if a[-2:] in ("_I", "_D") else a}_{sentido}':
                    continue
                suyos.add(k)
                fila = dict(musculo=g, oliva=lado)
                for nombre, cuando in (('par > 0', lleva & (par > 0)), ('par < 0', lleva & (par < 0)), ('recién suelto', ~lleva & (hace <= 10)), ('suelto', hace > 10)):
                    fila[nombre] = dict(seg=round(float(cuando.sum()) * 0.02, 1), hz=round(float(hz[cuando, k].mean()), 2) if cuando.any() else None,
                                        avisa=[round(float((veces[cuando, k] > v).mean()), 3) for v in VECES] if cuando.any() else None)
                sale.append(fila)
                print(f'   {g:18} oliva {lado}   ' + '   '.join(f'{n}: {v["hz"]} Hz, avisa {v["avisa"]}' for n, v in fila.items() if isinstance(v, dict)), flush=True)
    demas = sorted((([round(float((veces[:, k] > v).mean()), 4) for v in VECES], f'{quien[k][1]} ({quien[k][0]})') for k in range(len(quien)) if k not in suyos), reverse=True)
    print('   los demás, lo que más avisan:', ', '.join(f'{n} {x}' for x, n in demas[:6]), '; de media', np.round(np.mean([x for x, _ in demas], 0), 4).tolist(), flush=True)
    if op.get('salida'):
        with open(os.path.join(AQUI, 'datos', f'p134_{op["salida"]}.json'), 'w', encoding='utf-8') as f:
            json.dump(dict(leccion=leccion, segundos=seg, correa=op.get('correa', ''), memoria=c.memoria, veces=VECES, fondo=round(o['fondo'], 3), ayuda=round(float(lleva.mean()), 3),
                           musculos=sale, demas={n: x for x, n in demas}), f, ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
