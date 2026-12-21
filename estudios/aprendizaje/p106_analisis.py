"""Recalcula y audita el piloto P105/P106. Escribe tablas Markdown por stdout."""
import argparse
import json
import math
from pathlib import Path

import numpy as np

from medidas_marcha import medir, por_ventanas
from p106_pares import TIC, PRE, ENTRENA, FIN, LAVADO, POST, TAU, DESFASE, desplazar

SERIES = ('t', 'x', 'z', 'rumbo')
ENTORNO = ('plantilla', 'firma', 'escala', 'desarrollo', 'semilla', 'hilos', 't0_ms',
           'dispositivo', 'memoria', 'guia', 'mundo', 'plast', 'presion', 'compresion')
MINUTO = round(60 / TIC)


def exigir(condicion, mensaje):
    if not condicion:
        raise ValueError(mensaje)


def leer(ruta):
    with np.load(ruta) as f:
        d = dict(f)
    m = d['meta'] = json.loads(d['meta'].item())
    n = round(m['segundos'] / TIC)
    exigir(m['desbordes'] == m['desbordes_iniciales'] == 0, f'{ruta}: desbordes')
    exigir(all(np.isfinite(v).all() for k, v in d.items() if k != 'meta'), f'{ruta}: no finitos')
    np.testing.assert_array_equal(d['t'], np.arange(n + 1) * TIC)
    exigir(d['av'].shape == d['vigilia'].shape == (n,), f'{ruta}: duración')
    # Reconstrucción independiente del avance por tic en las coordenadas del mundo.
    ang = np.radians(d['rumbo'][1:])
    np.testing.assert_allclose(np.diff(d['x']), -np.sin(ang) * d['av'], atol=1e-10)
    np.testing.assert_allclose(np.diff(d['z']), np.cos(ang) * d['av'], atol=1e-10)
    return d


def auditar(d, base, tipo, modo):
    m = d['meta']
    exigir(all(m[k] == base['meta'][k] for k in ENTORNO), 'Entorno distinto al de P105')
    exigir(m['mensaje'] == tipo and m['modo'] == modo, 'Condición incorrecta')
    exigir(m['fases_tics'] == [PRE, ENTRENA, LAVADO, POST] and len(d['av']) == FIN + LAVADO + POST,
           'Fases inesperadas')
    exigir(m['desfase_tics'] == DESFASE and m['tau_s'] == TAU and m['compresion_cuerpo'] == 72,
           'Calendario, media o cuerpo divergentes')
    for k in SERIES + ('av', 'vigilia'):
        limite = PRE + int(k in SERIES)
        np.testing.assert_array_equal(d[k][:limite], base[k][:limite], err_msg='Base diferente en ' + k)
    for k, ancho, bajo, alto in [('mapa', 160, -3, 2), ('tono', 58, -3, 3)]:
        v = d[k]
        exigir(v.shape == (1 + ENTRENA // MINUTO, ancho) and not v[0].any(), k + ' inicial')
        exigir(v.min() >= bajo and v.max() <= alto, k + ' fuera de límites')
    exigir(d['traza'].shape == (ENTRENA, 4, 2), 'Traza incompleta')
    np.testing.assert_array_equal(d['comps'], [45, 46])
    dop, original, media, aplicado = d['traza'].transpose(1, 0, 2)
    positivo = np.maximum(dop, 0)
    np.testing.assert_allclose(original, positivo / (positivo + 0.5), rtol=2e-7)
    np.testing.assert_array_equal(media[0], [0, 0])
    a = math.exp(-TIC / TAU)
    np.testing.assert_allclose(media[1:], a * media[:-1] + (1 - a) * original[:-1], atol=1e-13)
    np.testing.assert_allclose(aplicado, original - media if tipo == 'centrado' else original)
    exigir(d['supera'].shape == d['av'].shape and not d['supera'][:PRE].any()
           and not d['supera'][FIN:].any(), 'Criterio fuera de fase')
    if modo == 'contingente':
        esperadas = []
        for k in np.flatnonzero(d['supera']):
            if not esperadas or k - esperadas[-1] >= 60:
                esperadas.append(k)
        np.testing.assert_array_equal(d['gotas'], esperadas)


def medidas(d, i, j):
    serie = [d[k][i:j + 1] for k in SERIES]
    r = medir(*serie, giro_max_grados_s=160)
    v = por_ventanas(*serie, ventana_s=10)
    r['mediana'] = np.median([w['rectitud'] for w in v])
    r['dirigidas'] = sum(w['clase'] == 'marcha_dirigida' for w in v)
    r['ventanas'] = len(v)
    r['vmin'] = d['vigilia'][i:j].min()
    r['vmax'] = d['vigilia'][i:j].max()
    return r


def coseno(x, y):
    norma = np.linalg.norm(x) * np.linalg.norm(y)
    return float(x @ y) / norma if norma > 0 else None


def controles(con, aco):
    g = con['gotas']
    np.testing.assert_array_equal(aco['gotas'], desplazar(g))
    # Contrafactual descriptivo. La acción registrada no cambiará al mover las fechas.
    supera = aco['supera'][PRE:FIN]
    coincidencias = [int(supera[(g - PRE + k) % ENTRENA].sum()) for k in range(ENTRENA)]
    return [len(g), coincidencias[146], coincidencias[DESFASE],
            *(f'{x:.2f}' for x in np.percentile(coincidencias, [5, 50, 95])),
            f'{100 * supera.mean():.1f}']


def tabla(titulo, columnas, filas):
    print(f'\n## {titulo}\n')
    print('| ' + ' | '.join(columnas) + ' |')
    print('|' + '---|' * len(columnas))
    for fila in filas:
        print('| ' + ' | '.join(str(x) for x in fila) + ' |')


def comparar_recarga(carpeta, nombre, d, retirar=False):
    prefijo = 'sin_mapa_tono' if retirar else 'recarga'
    r = leer(carpeta / f'{prefijo}_{nombre}.npz')
    m = r['meta']
    exigir(m['origen'] == nombre + '.npz' and m['fase'] == 'recarga', 'Origen de recarga incorrecto')
    exigir(m['rama'] == ('sin_mapa_tono' if retirar else 'intacta'), 'Rama de recarga incorrecta')
    exigir(all(m[k] == d['meta'][k] for k in ('estado', 'firma', 'semilla', 'desarrollo', 'mensaje',
                'modo', 'mundo', 'presion', 'compresion_cuerpo', 'plast')), 'Recarga ajena')
    exigir(len(r['av']) == POST and m['pasos_iniciales'] == FIN + LAVADO, 'Duración de recarga incorrecta')
    np.testing.assert_array_equal([r[k][0] for k in ('x', 'z', 'rumbo')], [20, 34, 0])
    return medidas(r, 0, POST)


def analizar(carpeta, tipos, recarga=False, ablacion=False):
    bases, conducta, contraste, gotas, pesos, minutos = [], [], [], [], [], []
    recargas = []
    retiradas = []
    for i in (1, 2):
        base = leer(carpeta / f'base{i}.npz')
        exigir(base['meta']['semilla'] == i and len(base['av']) == 3600, 'Base incorrecta')
        r = medidas(base, 0, 3600)
        bases.append([i, *[f'{r[k]:.3f}' for k in ('longitud_m', 'adelante_m', 'atras_m',
                       'desplazamiento_m', 'avance_eje_m', 'vueltas', 'rectitud', 'mediana')],
                      f"{r['dirigidas']}/{r['ventanas']}"])
        for tipo in tipos:
            par, cambios = [], []
            for modo in ('contingente', 'acoplado'):
                nombre = f'{tipo}_{modo[:3]}{i}'
                d = leer(carpeta / (nombre + '.npz'))
                auditar(d, base, tipo, modo)
                par.append(d)
                antes = medidas(d, 0, PRE)
                despues = medidas(d, FIN + LAVADO, FIN + LAVADO + POST)
                pre, post = antes['avance_rumbo_m_min'], despues['avance_rumbo_m_min']
                cambios.append(post - pre)
                if recarga:
                    re = comparar_recarga(carpeta, nombre, d)
                    recargas.append([nombre, f'{post:.3f}', f"{re['avance_rumbo_m']:.3f}",
                                     f"{re['avance_rumbo_m']-pre:+.3f}", f"{re['desplazamiento_m']:.3f}",
                                     f"{re['rectitud']:.3f}", f"{re['mediana']:.3f}",
                                     f"{re['dirigidas']}/{re['ventanas']}", f"{re['vmin']:.3f}–{re['vmax']:.3f}"])
                    if ablacion:
                        sin = comparar_recarga(carpeta, nombre, d, retirar=True)
                        efecto = re['avance_rumbo_m'] - sin['avance_rumbo_m']
                        retiradas.append([nombre, f"{re['avance_rumbo_m']:.3f}", f"{sin['avance_rumbo_m']:.3f}",
                                          f'{efecto:+.3f}', f"{sin['desplazamiento_m']:.3f}",
                                          f"{sin['mediana']:.3f}", f"{sin['dirigidas']}/{sin['ventanas']}"])
                conducta.append([nombre, f'{pre:.3f}', f'{post:.3f}', f'{post-pre:+.3f}',
                                 *[f'{despues[k]:.3f}' for k in ('desplazamiento_m', 'avance_eje_m',
                                   'atras_m', 'vueltas', 'rectitud', 'mediana')],
                                 f"{despues['dirigidas']}/{despues['ventanas']}"])
                for j in range(ENTRENA // MINUTO):
                    a, b = PRE + j * MINUTO, PRE + (j + 1) * MINUTO
                    t = d['traza'][a - PRE:b - PRE]
                    n = np.count_nonzero((a <= d['gotas']) & (d['gotas'] < b))
                    v = d['vigilia'][a:b]
                    minutos.append([nombre, j + 1, n, f"{d['av'][a:b].sum():.3f}",
                                    f'{v.min():.3f}–{v.max():.3f}', f'{t[:, 1].mean():.5f}',
                                    f'{t[:, 3].mean():.5f}', f"{abs(d['mapa'][j+1]).mean():.4f}",
                                    f"{abs(d['tono'][j+1]).mean():.4f}"])
                pesos.append([nombre, *[int(np.count_nonzero((d[k][-1] <= -3) | (d[k][-1] >= limite)))
                                        for k, limite in (('mapa', 2), ('tono', 3))],
                              f"{d['vigilia'].min():.4f}–{d['vigilia'].max():.4f}",
                              f"{d['meta']['pico_kib']/1024:.1f}"])
            exigir(par[1]['meta']['origen'] == f'{tipo}_con{i}.npz', 'Origen incoherente')
            gotas.append([i, tipo, *controles(*par)])
            cos = [coseno(par[0][k][-1], par[1][k][-1]) for k in ('mapa', 'tono')]
            contraste.append([i, tipo, *(f'{x:+.3f}' for x in [*cambios, cambios[0] - cambios[1]]),
                              *(f'{x:.3f}' if x is not None else 'indefinido' for x in cos)])
    print('# Auditoría de las trayectorias y los pares')
    print('\nDistancias en metros. Las fases previa y posterior duran un minuto cada una. '
          'R10 es la mediana de la rectitud en ventanas de diez segundos. '
          'La columna dirigidas cuenta ventanas según los umbrales de medidas_marcha.py.')
    tabla('P105 · Tres minutos sin premios', ['Ruido', 'Longitud', 'Frente', 'Atrás', 'Despl.', 'Eje',
          'Vueltas', 'Rectitud', 'R10', 'Dirigidas'], bases)
    tabla('P106 · Cambio de avance en m/min y cosenos finales', ['Ruido', 'Mensaje', 'Δ contingente',
          'Δ acoplado', 'Diferencia', 'Mapa', 'Tono'], contraste)
    tabla('Avance por minuto y geometría del minuto posterior', ['Ensayo', 'Antes', 'Después', 'Cambio',
          'Despl.', 'Eje', 'Atrás', 'Vueltas', 'Rectitud', 'R10', 'Dirigidas'], conducta)
    if recarga:
        tabla('P107 · Un minuto desde el estado guardado y un mundo reiniciado',
              ['Ensayo', 'Continuo', 'Recarga', 'Δ desde antes', 'Despl.', 'Rectitud', 'R10', 'Dirigidas',
               'Vigilia'], recargas)
    if ablacion:
        tabla('P107 · Efecto conjunto de mapa y tono en un minuto desde las mismas copias',
              ['Ensayo', 'Intacta', 'Sin ambos', 'Intacta − sin ambos', 'Despl. sin ambos', 'R10 sin ambos',
               'Dirigidas sin ambos'], retiradas)
    print('\nLas coincidencias se calculan sobre la trayectoria del acoplado observado, '
          'sin refractario y con su criterio local. Se comparan las mismas fechas de origen a 7,3 y 30 s '
          'con los percentiles para todos los desplazamientos circulares. No son pruebas de significación.')
    tabla('Gotas y coincidencias con la acción del acoplado', ['Ruido', 'Mensaje', 'Gotas', '7,3 s',
          '30 s real', 'P5', 'P50', 'P95', '% tics elegibles'], gotas)
    tabla('Pesos en los límites al final y recursos', ['Ensayo', 'Mapa de 160', 'Tono de 58',
          'Vigilia global', 'Pico RSS MiB'], pesos)
    tabla('Entrenamiento por minuto y medias absolutas de los pesos al cierre de cada minuto',
          ['Ensayo', 'Min', 'Gotas', 'Avance', 'Vigilia', 'Mensaje original', 'Aplicado', 'Mapa', 'Tono'], minutos)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('carpeta', type=Path)
    p.add_argument('--tipos', choices=['original', 'centrado'], nargs='+', default=['original', 'centrado'])
    p.add_argument('--recarga', action='store_true')
    p.add_argument('--ablacion', action='store_true')
    a = p.parse_args()
    analizar(a.carpeta, a.tipos, a.recarga or a.ablacion, a.ablacion)
