# -*- coding: utf-8 -*-
"""Auditoría de un ensayo de P106 con la exploración regenerada fuera del motor.

P106 graba el mensaje aplicado cada 50 ms y los pesos al cierre de cada minuto, pero no la exploración.  Aquí se
regenera con exploracion_semilla.py (semilla, reloj y fases salen de `meta`) y con ella:
  1. se rehacen el mapa y el tono marca a marca, con su recorte, y se comparan con los grabados: si coinciden, la
     exploración, el mensaje y el recorte quedan comprobados a la vez;
  2. se mide cuánto de lo escrito es el paseo de la exploración (lo que se deduce de la semilla sola);
  3. se pregunta si el premio informó de lo que se exploraba: lo escrito por el mensaje con la exploración de su
     semilla frente a lo que escribiría con la de otras 200 semillas (alrededor de un minuto por ensayo).
Lee el NPZ sin modificarlo.  No simula ningún cerebro.

    python3 docs/coordinacion/claude/p106_exploracion.py ensayo.npz [otro.npz ...]
"""
import json
from pathlib import Path
import sys

import numpy as np

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from exploracion_semilla import CLAVE_MAPA, ESPEJO, EXPLORA_S, MEDIA_S, PASO, T_CONS, cos, exploracion, frente_a_otras_semillas  # noqa: E402

ZONA_TONO = np.tile(np.arange(29), 2)                      # 29 zonas de un hemisferio y luego las del otro
HEMI = dict(mapa=np.tile([0, 1], 80), tono=np.repeat([0, 1], 29))
TOPES = dict(mapa=(-3.0, 2.0), tono=(-3.0, 3.0))
MEMORIA = dict(explora_s=EXPLORA_S, explora_media_s=MEDIA_S, explora_paso=PASO, explora_espejo=ESPEJO,
               explora_mapa_paso=PASO, explora_mapa_espejo=ESPEJO)


def leer(ruta):
    with np.load(ruta) as f:
        d = {k: f[k] for k in f.files}
    d['meta'] = json.loads(d['meta'].item())
    return d


def exploraciones(d):
    """La `media` del mapa (160) y del tono (58) en cada marca del entrenamiento."""
    meta = d['meta']
    pre, entrena = meta['fases_tics'][:2]
    memoria = meta.get('memoria') or {}
    for k, v in MEMORIA.items():
        if k in memoria and float(memoria[k]) != v:
            raise ValueError(f'{k} = {memoria[k]}: este guion supone {v}')
    if not np.all(d['vigilia'][pre:pre + entrena] >= 1.0):
        raise ValueError('La vigilia baja de 1 durante el entrenamiento: la exploración del mapa ya no se deduce solo del reloj')
    t_enciende = int(meta['t0_ms']) + T_CONS * pre
    return dict(mapa=exploracion(meta['semilla'], t_enciende, entrena, CLAVE_MAPA, s=float(memoria.get('explora_mapa', 0.7))),
                tono=exploracion(meta['semilla'], t_enciende, entrena, ZONA_TONO, mapa=False))


def rehacer(aplicado, E, hemi, lo, hi, cada=1200):
    """Pesos al empezar y al cierre de cada minuto (y al final), como los guarda P106.  aplicado: (marcas, 2)."""
    A = PASO * aplicado[:, hemi]
    w, fotos = np.zeros(E.shape[1]), [np.zeros(E.shape[1])]
    for i in range(E.shape[0]):
        w += A[i] * E[i]
        np.clip(w, lo, hi, out=w)
        if (i + 1) % cada == 0 or i + 1 == E.shape[0]:
            fotos.append(w.copy())
    return np.array(fotos)


def informe(ruta, pierna, otras=200):
    d = leer(ruta)
    meta = d['meta']
    pre, entrena = meta['fases_tics'][:2]
    print(f"\n{Path(ruta).name}: semilla {meta['semilla']}, {meta.get('modo')}, mensaje {meta.get('mensaje')}, {entrena * T_CONS / 1000:.0f} s de entrenamiento, {d['gotas'].size} gotas")
    E = exploraciones(d)
    original, aplicado = d['traza'][:, 1], d['traza'][:, 3]
    print('  1. Pesos rehechos frente a los grabados (diferencia máxima al cierre de cada minuto)')
    for que in ('mapa', 'tono'):
        err = {}
        for nombre, a in (('como están', aplicado), ('hemisferios cambiados', aplicado[:, ::-1])):
            f = rehacer(a, E[que], HEMI[que], *TOPES[que])
            err[nombre] = np.abs(f - d[que]).max(1) if f.shape == d[que].shape else np.array([np.inf])
        mejor = min(err, key=lambda k_: err[k_].max())
        print(f'     {que}: columnas de la traza {mejor}: ' + ' '.join(f'{e:.1e}' for e in err[mejor])
              + f'   (con la otra asignación, hasta {max(v.max() for k_, v in err.items() if k_ != mejor):.1e})')
        if mejor != 'como están':
            print('        ojo: para este valor la primera columna de la traza es el segundo hemisferio')
    print('  2. Lo escrito frente al paseo de la exploración (suma de la exploración de su semilla, sin dopamina)')
    for que in ('mapa', 'tono'):
        w, paseo = d[que][-1], E[que].sum(0)
        a = float(w @ paseo / (paseo @ paseo))
        r = w - a * paseo
        lo, hi = TOPES[que]
        print(f'     {que}: |w| medio {np.abs(w).mean():.3f}; en el tope {int(((w <= lo) | (w >= hi)).sum())}; parecido con el paseo {cos(w, paseo):+.2f}; '
              f'el paseo explica el {100 * (1 - (r @ r) / (w @ w)) if w.any() else float("nan"):.0f} % del tamaño al cuadrado; mensaje medio que lo ajusta {a / PASO:.4f} '
              f'(mensaje original medio {original.mean():.4f}, aplicado medio {aplicado.mean():+.4f})')
    print(f'  3. ¿Informó el premio de lo que se exploraba?  Lo escrito por el mensaje original (menos su media) con la exploración de su')
    print(f'     semilla, frente a lo que escribiría con la de {otras} semillas ajenas: percentil sin desfase; percentil del máximo con el mensaje')
    print('     hasta 4 s antes o después; cociente con la mediana ajena.  Sin relación, los percentiles caen en cualquier sitio.')
    t_enciende = int(meta['t0_ms']) + T_CONS * pre
    mensajes = {'': original - original.mean(0)}
    filas = frente_a_otras_semillas(mensajes, meta['semilla'], t_enciende, CLAVE_MAPA, HEMI['mapa'], {'mapa, pierna': pierna, 'mapa, resto': ~pierna},
                                    s=float((meta.get('memoria') or {}).get('explora_mapa', 0.7)), otras=otras)
    filas.update(frente_a_otras_semillas(mensajes, meta['semilla'], t_enciende, ZONA_TONO, HEMI['tono'], {'tono': np.ones(58, bool)}, mapa=False, otras=otras))
    for (_, g), (p0, pmax, cociente) in filas.items():
        print(f'     {g:12s}: percentil {p0:3.0f}; del máximo entre -4 y +4 s, {pmax:3.0f}; cociente {cociente:.2f}')
    return d, E


def main():
    orden = json.loads((AQUI / 'resultados' / 'orden_mapa_w1.json').read_text(encoding='utf-8'))['conexiones']
    pierna = np.array([c['pierna'] for c in orden])
    vistos = {}
    for ruta in sys.argv[1:]:
        d, _ = informe(ruta, pierna)
        vistos[(d['meta']['semilla'], d['meta'].get('mensaje'), d['meta'].get('modo'))] = d
    pares = [(k, vistos[k], vistos[k[:2] + ('acoplado',)]) for k in vistos if k[2] == 'contingente' and k[:2] + ('acoplado',) in vistos]
    if pares:
        print('\nPares premio-control (misma semilla y mensaje): parecido de lo escrito')
    for (semilla, mensaje, _), con, aco in pares:
        print(f'  semilla {semilla}, {mensaje}: ' + ';  '.join(
            f'{que} {cos(con[que][-1], aco[que][-1]):+.2f}' + (f" (pierna {cos(con[que][-1][pierna], aco[que][-1][pierna]):+.2f})" if que == 'mapa' else '')
            for que in ('mapa', 'tono')))


if __name__ == '__main__':
    main()
