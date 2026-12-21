"""Recalcular contrastes de retirada y transferencia acordados en 0010."""
import argparse
from pathlib import Path
import numpy as np

from p106_analisis import ENTORNO, POST, PRE, comparar_recarga, exigir, leer, medidas, tabla


def analizar(carpeta, mensaje):
    doble, transferencias, diferencias = [], [], []
    for i in (1, 2):
        adulto = leer(carpeta / f'base{i}.npz')
        inicio = medidas(adulto, 0, PRE)['avance_rumbo_m']
        valores = []
        for modo in ('con', 'aco'):
            nombre = f'{mensaje}_{modo}{i}'
            d = leer(carpeta / (nombre + '.npz'))
            continua = float(d['av'][-POST:].sum())
            intacta, sin = (comparar_recarga(carpeta, nombre, d, retirar)['avance_rumbo_m']
                            for retirar in (False, True))
            diferencias.append(intacta - continua)
            t = leer(carpeta / f'trasplante_{nombre}.npz')
            exigir(t['meta']['origen'] == nombre + '.npz' and t['meta']['fase'] == 'trasplante'
                   and t['meta']['pasos_iniciales'] == 0 and len(t['av']) == POST
                   and all(t['meta'][k] == adulto['meta'][k] for k in ENTORNO),
                   'Adulto o donante incorrecto')
            np.testing.assert_array_equal([t[k][0] for k in ('x', 'z', 'rumbo')], [20, 34, 0])
            r = medidas(t, 0, POST)
            avance = r['avance_rumbo_m']
            transferencias.append([nombre, f'{inicio:.3f}', f'{avance:.3f}', f'{avance-inicio:+.3f}',
                                   f"{r['desplazamiento_m']:.3f}", f"{r['avance_eje_m']:.3f}",
                                   f"{r['mediana']:.3f}", f"{r['dirigidas']}/{r['ventanas']}"])
            valores.append([continua, intacta, sin, avance])
        a, b = np.array(valores)
        p, intacto, retirado, t = a - b
        doble.append([i, *(f'{x:+.3f}' for x in (p, intacto, retirado, intacto-retirado, b[1]-b[2], t))])
    rms = np.sqrt(np.mean(np.square(diferencias)))
    print(f'# P107 y P109 · Dependencia del mapa y el tono con el mensaje {mensaje}')
    print('\nCada D resta el avance del acoplado al contingente, en metros por minuto. '
          'I es la recarga intacta y S es la recarga sin ambos vectores motores. '
          'T es el adulto inicial que recibe solo esos vectores del estado donante.')
    print(f'\nLa raíz de la media de los cuadrados de las cuatro diferencias entre recarga intacta '
          f'y continuación es {rms:.3f} m/min.')
    if mensaje == 'original':
        print('El umbral para poder interpretar P9 a P12 es 3 m/min.')
    else:
        print('Comparación exploratoria adicional. Las predicciones P9 a P12 solo se fijaron para el mensaje original.')
    tabla('Contrastes por ruido', ['Ruido', 'D continua', 'D(I)', 'D(S)', 'D(I) − D(S)',
          'I − S en control', 'D(T)'], doble)
    tabla('Un minuto de marcha con los pesos transferidos',
          ['Donante', 'Base', 'T', 'T − base', 'Despl.', 'Eje', 'R10', 'Dirigidas'], transferencias)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('carpeta', type=Path)
    p.add_argument('--mensaje', choices=['original', 'centrado'], default='original')
    a = p.parse_args()
    analizar(a.carpeta, a.mensaje)
