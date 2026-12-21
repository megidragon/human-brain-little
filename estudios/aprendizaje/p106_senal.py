"""Revisión secundaria de la señal en P106 con las funciones de Claude de 0006."""
import argparse
from pathlib import Path
import sys

import numpy as np

from p106_analisis import leer, tabla
from p106_pares import PRE, FIN, ENTRENA, TAU, TIC

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'docs/coordinacion/claude'))
from p106_exploracion import exploraciones, HEMI, TOPES, rehacer, cos
from premio_giro import autocorr, juzgar, ventanas


def alrededor(m, gotas, ancho=20):
    """Un segundo antes y después de iniciar el estímulo, sin índices circulares."""
    i = gotas + 1 - PRE
    validos = i[(i >= ancho) & (i + ancho <= len(m))]
    if not validos.size:
        raise ValueError('Ninguna gota con ambas ventanas completas')
    puntos = validos[:, None] + np.arange(ancho)
    return len(validos), m[puntos - ancho].mean(), m[puntos].mean()


def corregir(original, previa):
    """Normaliza solo la masa de las observaciones anteriores. Primer tic sin historia."""
    masa = -np.expm1(-np.arange(len(original)) * TIC / TAU)
    return original - np.divide(previa, masa[:, None], out=np.zeros_like(previa), where=masa[:, None] > 0)


def informe(rutas):
    jueces, senal, pesos = [], [], []
    for ruta in rutas:
        d = leer(ruta)
        nombre = ruta.stem
        v = ventanas(d['x'], d['z'], d['rumbo'], d['av'])
        # Conservar el historial previo pero excluir lavado y evaluación.
        supera, gotas = juzgar(v['p95'][:FIN])
        np.testing.assert_array_equal(supera, np.flatnonzero(d['supera']))
        if d['meta']['modo'] == 'contingente':
            np.testing.assert_array_equal(gotas, d['gotas'])
        j = v['p95'][PRE:FIN]
        giro = abs(v['giro'])
        giro_ent = giro[PRE:FIN]
        inicio, _ = juzgar(v['inicio'][:FIN])
        comunes = np.intersect1d(supera, inicio).size
        jueces.append([nombre, f'{autocorr(j, 80):+.2f}', f'{autocorr(j, 160):+.2f}',
                       f'{np.corrcoef(j, giro_ent)[0,1]:+.2f}', f'{giro_ent.mean():.1f}',
                       f'{giro[supera].mean():.1f}', f"{giro[d['gotas']].mean():.1f}",
                       f'{100*comunes/len(supera):.1f}'])
        dop, original, previa, aplicado = d['traza'].transpose(1, 0, 2)
        n, antes, despues = alrededor(original, d['gotas'])
        senal.append([nombre, n, f'{antes:.4f}', f'{despues:.4f}', f'{despues-antes:+.4f}',
                      f'{original.mean():.4f}', f'{aplicado[:1200].mean():+.4f}',
                      f'{aplicado[1200:].mean():+.4f}'])
        alternativas = [original, original - previa, corregir(original, previa)]
        for que, ex in exploraciones(d).items():
            pasos = ex.sum(0)
            def reconstruir(m):
                return rehacer(m, ex, HEMI[que], *TOPES[que])
            # El orden [45, 46] de la traza corresponde a I y D.
            np.testing.assert_allclose(reconstruir(aplicado), d[que], atol=1e-8, rtol=0)
            pesos.append([nombre, que, f"{cos(d[que][-1], pasos):+.3f}",
                          *(f'{cos(reconstruir(m)[-1], pasos):+.3f}' for m in alternativas)])
    print('# Señal de premio y cambios de pesos en P106')
    print('\nSolo se evalúan los 300 s de entrenamiento. R4 y R8 son las autocorrelaciones '
          'del avance en ventanas de 4 s a los retardos de 4 y 8 s. R giro es la correlación '
          'con el valor absoluto del giro neto en esa ventana. Los giros son grados medios en valor '
          'absoluto para todos los tics, los que superan el listón y los que reciben gota. '
          'Inicio indica el porcentaje de tics que superan el listón de P95 y también el que '
          'mide avance proyectado en el rumbo inicial de la ventana.')
    tabla('Qué mide el criterio de marcha', ['Ensayo', 'R4', 'R8', 'R giro', 'Giro global', 'Superan',
          'Gotas', 'Inicio %'], jueces)
    print('\nMensaje original promedio de los dos hemisferios un segundo antes y un segundo desde '
          'la entrada de la gota en la observación. Se excluyen eventos con ventanas truncadas. '
          'Las tres últimas columnas usan todos los tics del tramo indicado.')
    tabla('Respuesta alrededor de la gota', ['Ensayo', 'Gotas válidas', 'Antes', 'Después', 'Cambio',
          'Original 300 s', 'Aplicado 0–60 s', 'Aplicado 60–300 s'], senal)
    print('\nCoseno frente a la suma de la exploración regenerada. Para cada serie se recalculan '
          'las escrituras con recorte sobre la misma señal y las mismas marcas. En la última columna '
          'se divide la media previa por la masa observada desde el arranque. La simulación fuera '
          'del motor ignora cambios de conducta y de dopamina inducidos por un cambio de regla.')
    tabla('Efecto del arranque en frío sobre los pesos', ['Ensayo', 'Vector', 'Observado', 'Original',
          'Centrado', 'Centrado corregido'], pesos)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('rutas', nargs='+', type=Path)
    informe(p.parse_args().rutas)
