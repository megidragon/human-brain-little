# -*- coding: utf-8 -*-
"""P136. ¿En qué eslabón nace el temblor de la orden del cuello?

P135: con los pesos de las microzonas quietos y la cabeza sujeta, un músculo a media fuerza sube y baja entre nada y casi todo.  Aquí se cuentan las
espigas de cada eslabón de su cadena, turno a turno (20 ms):

    Purkinje -> núcleo -> núcleo rojo -> premotoras -> motoneuronas -> orden

De cada uno sale su tasa, cuánto tiembla en 20 y en 200 ms (la variación de las espigas del grupo, en veces la que tendrían si cada neurona fuera por su
cuenta) y con cuántos milisegundos de diferencia va a la par de la orden.  Donde la cuenta salta de unas pocas veces a muchas, ahí nace.

    CEREBRO_GUIA=... python p136_eslabones.py PLANTILLA [pesos=0.3,0.33,0.36] [musculo=cuello_extensor] [leccion=cabeza] [seg=20] [salida=NOMBRE] [cambia=via*:0.5|via*:2] [variantes=…;…]

`pesos`: los de las fibras paralelas de ese músculo, en veces su tope; el contrario se queda en 0,3.  `cambia`: por cuánto se multiplican los
pesos de las proyecciones de una vía (p130_tensar.cambiar).  `variantes`: varios cambios más, probados uno a uno y separados por punto y coma.
"""
import itertools
import json
import os
import sys

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(AQUI)))


def variacion(n, junta):
    """Varianza partido por media de las espigas de un grupo, contadas de `junta` en `junta` turnos: 1 si cada neurona va por su cuenta."""
    x = n[:n.size // junta * junta].reshape(-1, junta).sum(1)
    return round(float(x.var() / max(x.mean(), 1e-9)), 1)


def main():
    plantilla, op = sys.argv[1], dict(a.split('=', 1) for a in sys.argv[2:])
    from cerebro.interfaz import Cuerpo
    from cerebro.interfaz.__main__ import cerebro_adulto
    from entrenamiento.fisica.alumnos import Cerebro
    from entrenamiento.fisica.examen import vivir
    from p130_tensar import cambiar, fibras
    seg, leccion, mio = float(op.get('seg', 20)), op.get('leccion', 'cabeza'), op.get('musculo', 'cuello_extensor')
    otro = mio.replace('extensor', 'X').replace('flexor', 'extensor').replace('X', 'flexor')
    c = cerebro_adulto(carpeta=plantilla, dispositivo='gpu')
    al = Cerebro(Cuerpo(c, dt_ms=20, fisiologia=True, compresion=72.0, deglucion='refleja', detalle='minimo'))
    r, seg_ = c.red, mio.rpartition('_')[0]
    if op.get('cambia'):
        cambiar(c, op['cambia'])
    cadena = {}
    for h, c_ in (('I', 'D'), ('D', 'I')):                      # la microzona de un lado manda en su mismo lado: cruza dos veces
        for nombre, pob in (('Purkinje', f'cbl.zonas.{h}.purkinje'), ('núcleo', f'cbl.zonas.{h}.nucleo'), ('rojo', f'mes.rojo.{c_}.zonas'),
                            ('premotoras', f'med.premotora.{h}.brazo' if f'med.premotora.{h}.brazo' in r.idx else f'med.premotora.{h}.glu'),
                            ('Ia que la frenan', f'med.ia.{h}.GABA')):
            cadena[h, nombre] = r.rango(pob, otro if nombre.startswith('Ia') else mio)
        cadena[h, 'motoneuronas'] = r.rango(f'sal.medular.{h}.motoneuronas', mio)
    tramos, zonas, filas = list(cadena.values()), {m: fibras(c, m) for m in (mio, otro)}, []
    c.al_dia('syn_w')
    base = r.syn_w.copy()
    for cambio, w in itertools.product(op.get('variantes', '').split(';'), op.get('pesos', '0.3,0.33,0.36').split(',')):
        r.syn_w[:] = base
        c.a_la_tarjeta('syn_w')
        if cambio:
            cambiar(c, cambio)
        c.al_dia('syn_w')
        for m, f in ((mio, float(w)), (otro, 0.3)):
            for k, tope in zonas[m]:
                r.syn_w[k] = np.float32(f * tope)
        c.a_la_tarjeta('syn_w')
        cuentas, orden = [], []

        def apunta(m, le, accion, alfa):
            c.gpu.bajar_cuentas(tramos)
            cuentas.append([int(r.cuenta[a:b].sum()) for a, b in tramos])
            orden.append([accion['articulaciones'][f'{seg_}_{h}'][mio.rpartition('_')[2]] for h in 'ID'])
        al.empezar()
        with al.sin_aprender():
            vivir(leccion, al, 1.0, 101, None, segundos=seg, apuntes=apunta)
        n, y = np.diff(np.array(cuentas, float), axis=0)[100:], np.array(orden)[101:]
        for i, h in enumerate('ID'):
            print(f'peso {w}, lado {h}: orden {y[:, i].mean():.2f} ± {y[:, i].std():.2f}', flush=True)
            fila = dict(cambio=cambio, peso=float(w), lado=h, orden=[round(float(y[:, i].mean()), 3), round(float(y[:, i].std()), 3)])
            for k, (lado, nombre) in enumerate(cadena):
                if lado != h or (op.get('solo') and nombre not in op['solo'].split(',')):
                    continue
                a, b = cadena[lado, nombre]
                x = n[:, k]
                cc = [float(np.corrcoef(x[:x.size - d], y[d:, i])[0, 1]) if x.std() > 0 else 0.0 for d in range(8)]
                d = int(np.argmax(np.abs(cc)))
                fila[nombre] = dict(neuronas=b - a, hz=round(float(x.mean() / (b - a) / 0.02), 1), v20=variacion(x, 1), v200=variacion(x, 10), con_la_orden=round(cc[d], 2), adelanto_ms=20 * d)
                print(f'   {nombre:17} {b - a:4} neuronas  {fila[nombre]["hz"]:6.1f} Hz   temblor en 20 ms {fila[nombre]["v20"]:6.1f}   en 200 ms {fila[nombre]["v200"]:6.1f}   con la orden {cc[d]:+.2f}, {20 * d} ms antes', flush=True)
            filas.append(fila)
    if op.get('salida'):
        with open(os.path.join(AQUI, 'datos', f'p136_{op["salida"]}.json'), 'w', encoding='utf-8') as f:
            json.dump(filas, f, ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
