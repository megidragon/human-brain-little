# -*- coding: utf-8 -*-
"""La exploración lenta del mapa muscular y del tono, regenerada fuera del motor a partir de la semilla y del reloj.

El motor la saca de un generador sin estado, sembrado con (semilla, t // 250 ms) (Cerebro._mapa_paso y
Cerebro._explora_paso), así que no hace falta haberla grabado: basta saber la semilla, el instante en que se enciende
el aprendizaje y que la vigilia fue 1.  Aquí se comprueba contra la traza versionada y se usa para preguntar cuánto de
lo que quedó escrito en las sesiones de mapa6.sh se deduce solo de la semilla, sin saber nada de la conducta ni de las
gotas.  Solo lee datos versionados; no simula ningún cerebro.

    python3 docs/coordinacion/claude/exploracion_semilla.py > docs/coordinacion/claude/resultados/exploracion_semilla.txt
"""
import json
import math
from pathlib import Path

import numpy as np

AQUI = Path(__file__).resolve().parent
D = AQUI.parents[2] / 'estudios' / 'aprendizaje' / 'datos'
T_CONS, T_HOMEO = 50, 250                    # ms: cada cuánto se marca y cada cuánto se renueva el empujón
EXPLORA_S, MEDIA_S, ESPEJO = 5.0, 4.0, 0.9   # valores por omisión de activar_memoria
PASO = 0.025


def exploracion(semilla, t_enciende_ms, marcas, comun_de, s=1.0, mapa=True):
    """La `media` del motor en las `marcas` marcas de 50 ms que siguen a t_enciende_ms (la primera, 50 ms después).

    comun_de[i] dice qué empujón común comparte el valor i (la `clave` del mapa o la `zona` del tono).  mapa=True usa
    la siembra de _mapa_paso, (semilla, t // 250, 1), y multiplica por s = explora_mapa · vigilia; mapa=False, la de
    _explora_paso, (semilla, t // 250), con s = 1.  Supone vigilia 1 y que antes de encender no había exploración."""
    comun_de = np.asarray(comun_de)
    n, n_c = comun_de.size, int(comun_de.max()) + 1
    k = math.exp(-T_HOMEO / (1000.0 * EXPLORA_S))
    x, media, out = np.zeros(n), np.zeros(n), np.empty((marcas, n))
    for i in range(marcas):
        t = t_enciende_ms + (i + 1) * T_CONS
        media += T_CONS / (1000.0 * MEDIA_S) * (s * x - media)
        out[i] = media
        if t % T_HOMEO == 0:
            rng = np.random.default_rng((semilla & 0xFFFFFFFF, t // T_HOMEO, 1) if mapa else (semilla & 0xFFFFFFFF, t // T_HOMEO))
            comun, propio = rng.standard_normal(n_c)[comun_de], rng.standard_normal(n)
            x = k * x + math.sqrt(1.0 - k * k) * (math.sqrt(ESPEJO) * comun + math.sqrt(1.0 - ESPEJO) * propio)
    return out


CLAVE_MAPA = np.repeat(np.arange(80), 2)     # la misma conexión en los dos hemisferios, que alternan (I, D)


def frente_a_otras_semillas(mensajes, semilla, t_enciende_ms, comun_de, hemi, grupos, s=1.0, mapa=True, otras=200, margen=80, cada=4):
    """¿Escribe el mensaje más con la exploración de su propia semilla que con la de otras semillas?

    mensajes: {nombre: (marcas, 2)}, ya centrados, un hemisferio por columna.  hemi: el hemisferio de cada valor de la
    exploración.  grupos: {nombre: máscara de valores}.  Para cada mensaje y grupo devuelve tres números: el percentil
    del tamaño al cuadrado de lo escrito con la semilla propia entre los de `otras` semillas ajenas (de la 1001 en
    adelante); el percentil de su máximo cuando el mensaje se adelanta o se retrasa hasta `margen` marcas (4 s), frente
    al mismo máximo con las ajenas; y el cociente entre el tamaño propio y la mediana de los ajenos.  Si el premio no
    depende de lo explorado, los percentiles caen en cualquier sitio entre 0 y 100."""
    n = len(next(iter(mensajes.values())))
    L = np.r_[np.arange(0, margen + 1, cada), np.arange(n - margen, n, cada)]
    F = {k: np.conj(np.fft.rfft(m, axis=0)) for k, m in mensajes.items()}

    def tamanos(sem):
        FE = np.fft.rfft(exploracion(sem, t_enciende_ms, n, comun_de, s=s, mapa=mapa), axis=0)
        out = {}
        for k, f in F.items():
            W = np.fft.irfft(FE * f[:, hemi], n=n, axis=0)[L] ** 2          # W[l, j] = suma de mensaje[i - l] · exploración[i, j]
            for g, mk in grupos.items():
                out[k, g] = W[:, mk].sum(1)
        return out
    propio = tamanos(semilla)
    ajenos = [tamanos(o) for o in range(1001, 1001 + otras)]
    return {c: (100.0 * np.mean([a[c][0] < v[0] for a in ajenos]), 100.0 * np.mean([a[c].max() < v.max() for a in ajenos]),
                float(v[0] / np.median([a[c][0] for a in ajenos]))) for c, v in propio.items()}


def cos(a, b):
    na, nb = np.linalg.norm(a), np.linalg.norm(b)
    return float(a @ b / (na * nb)) if na > 0 and nb > 0 else float('nan')


def resto(w, paseo):
    """Lo que queda de w al quitarle su parte proporcional al paseo, y esa proporción."""
    a = float(w @ paseo / (paseo @ paseo))
    return w - a * paseo, a


def main():
    tr = np.load(D / 'p95_tr_traza.npy').astype(np.float64)
    print('1. Comprobación contra la traza versionada (p95_tr_traza.npy: 7200 marcas desde t = 102,05 s)')
    for semilla in (0, 1, 2, 3):
        m = exploracion(semilla, 102000, len(tr), CLAVE_MAPA, s=0.7)
        print(f'   semilla {semilla}: diferencia máxima con la traza {np.abs(m - tr[:, 3:]).max():.1e}; parecido {np.corrcoef(m.ravel(), tr[:, 3:].ravel())[0, 1]:+.4f}')
    print('   La traza es de la semilla 1, con explora_mapa = 0,7 y vigilia 1, y el aprendizaje encendido a los 102 s (42 s del adulto')
    print('   más 1 min de línea).  La diferencia es el redondeo de guardarla con 32 bits.')

    orden = json.loads((AQUI / 'resultados' / 'orden_mapa_w1.json').read_text(encoding='utf-8'))['conexiones']
    pierna = np.array([c['pierna'] for c in orden])
    # mapa6.sh: linea=3, minutos=24 -> el aprendizaje va de 42 + 180 = 222 s a 1662 s del reloj del cerebro
    T_ON, MARCAS = 222000, 24 * 1200
    print('\n2. Sesiones de mapa6.sh (24 min con premio, semillas 1 y 2): lo aprendido frente al «paseo» de su semilla')
    print('   paseo = suma de la exploración regenerada en los 24 min, sin dopamina ni conducta.  «a» = proporción que mejor ajusta;')
    print('   a / 0,025 sería el mensaje medio si la dopamina no tuviera relación con la exploración (en la traza: 0,036).')
    E = {s: exploracion(s, T_ON, MARCAS, CLAVE_MAPA, s=0.7) for s in (1, 2)}
    paseo = {s: E[s].sum(0) for s in (1, 2)}
    mapas = {k: np.load(D / f'p95_{k}_mapa.npy').astype(np.float64) for k in ('k_con1', 'k_aco1', 'k_con2', 'k_aco2', 'i_sinplast')}
    R = {}
    for k, w in mapas.items():
        s = 2 if k.endswith('2') else 1
        r, a = resto(w, paseo[s])
        R[k] = r
        libre = np.abs(w) < 1.9                                  # lejos de los topes (-3 y 2)
        print(f'   {k:10s}: parecido con el paseo de la semilla 1 {cos(w, paseo[1]):+.2f}, de la 2 {cos(w, paseo[2]):+.2f}; '
              f'a = {a:.5f} (mensaje medio {a / PASO:.3f}); el paseo explica el {100 * (1 - (r @ r) / (w @ w)):.0f} % del tamaño al cuadrado; '
              f'solo pierna {cos(w[pierna], paseo[s][pierna]):+.2f}, resto {cos(w[~pierna], paseo[s][~pierna]):+.2f}; '
              f'lejos de los topes ({int(libre.sum())}) {cos(w[libre], paseo[s][libre]):+.2f}')
    print('   ¿Cuándo se escribió?  Parecido de lo aprendido con el paseo acumulado hasta cada momento:')
    for k in ('k_con1', 'k_aco1', 'k_con2', 'k_aco2'):
        s = 2 if k.endswith('2') else 1
        acum = np.cumsum(E[s], 0)
        print(f'   {k:10s}: ' + '  '.join(f'{m} min {cos(mapas[k], acum[m * 1200 - 1]):+.2f}' for m in (3, 6, 12, 18, 24)))

    print('\n3. Lo que queda al quitar el paseo (lo único que puede venir del premio o de la conducta)')
    print('   tamaño = raíz de la media de cuadrados.  Si el premio enseñara algo propio de la tarea, lo que queda en las dos sesiones')
    print('   con premio se parecería entre semillas más que en los dos controles, y sobre todo en las conexiones de la pierna.')
    for k in ('k_con1', 'k_aco1', 'k_con2', 'k_aco2'):
        print(f'   {k:10s}: tamaño de lo aprendido {np.sqrt((mapas[k] ** 2).mean()):.2f}, de lo que queda {np.sqrt((R[k] ** 2).mean()):.2f} '
              f'(pierna {np.sqrt((R[k][pierna] ** 2).mean()):.2f}, resto {np.sqrt((R[k][~pierna] ** 2).mean()):.2f})')
    pares = (('premio 1 - control 1 (misma semilla)', 'k_con1', 'k_aco1'), ('premio 2 - control 2 (misma semilla)', 'k_con2', 'k_aco2'),
             ('premio 1 - premio 2 (otra semilla)', 'k_con1', 'k_con2'), ('control 1 - control 2 (otra semilla)', 'k_aco1', 'k_aco2'),
             ('premio 1 - control 2 (otra semilla)', 'k_con1', 'k_aco2'), ('control 1 - premio 2 (otra semilla)', 'k_aco1', 'k_con2'))
    for nombre, a, b in pares:
        print(f'   {nombre:38s}: parecido de lo aprendido {cos(mapas[a], mapas[b]):+.2f} (pierna {cos(mapas[a][pierna], mapas[b][pierna]):+.2f}, '
              f'resto {cos(mapas[a][~pierna], mapas[b][~pierna]):+.2f});  de lo que queda {cos(R[a], R[b]):+.2f} '
              f'(pierna {cos(R[a][pierna], R[b][pierna]):+.2f}, resto {cos(R[a][~pierna], R[b][~pierna]):+.2f})')
    rng = np.random.default_rng(2112)
    # cuánto vale un parecido entre semillas por azar: barajar las 80 conexiones (los dos hemisferios juntos) de una de las dos
    def azar(a, b, mk, n=4000):
        ia = np.flatnonzero(mk[0::2])
        A, B = a.reshape(80, 2)[ia], b.reshape(80, 2)[ia]
        v = [cos(A.ravel(), B[rng.permutation(len(ia))].ravel()) for _ in range(n)]
        return np.percentile(v, [2.5, 97.5])
    for nombre, mk in (('pierna', pierna), ('resto', ~pierna)):
        lo, hi = azar(R['k_con1'], R['k_con2'], mk)
        lo2, hi2 = azar(mapas['k_con1'], mapas['k_con2'], mk)
        print(f'   por azar (barajando conexiones), {nombre}: de lo que queda, de {lo:+.2f} a {hi:+.2f}; de lo aprendido, de {lo2:+.2f} a {hi2:+.2f}')

    print('\n4. El tono (58 zonas): mismo cálculo.  El reparto de zonas no está grabado; se prueban los dos posibles.')
    tonos = {k: np.load(D / f'p95_{k}_tono.npy').astype(np.float64) for k in ('k_con1', 'k_aco1', 'k_con2', 'k_aco2')}
    for nombre, zona in (('por bloques (29 zonas de un hemisferio y luego las del otro)', np.tile(np.arange(29), 2)),
                         ('alternadas (I, D)', np.repeat(np.arange(29), 2))):
        T = {s: exploracion(s, T_ON, MARCAS, zona, mapa=False).sum(0) for s in (1, 2)}
        print(f'   {nombre}: ' + '  '.join(f'{k} {cos(w, T[2 if k.endswith("2") else 1]):+.2f} (otra semilla {cos(w, T[1 if k.endswith("2") else 2]):+.2f})'
                                          for k, w in tonos.items()))
        if abs(cos(tonos['k_con1'], T[1])) > 0.5:
            Rt = {k: resto(w, T[2 if k.endswith('2') else 1])[0] for k, w in tonos.items()}
            print('      lo que queda: ' + '  '.join(f'{n_}: {cos(Rt[a], Rt[b]):+.2f}' for n_, a, b in
                                                    (('premio 1 - control 1', 'k_con1', 'k_aco1'), ('premio 2 - control 2', 'k_con2', 'k_aco2'),
                                                     ('premio 1 - premio 2', 'k_con1', 'k_con2'), ('control 1 - control 2', 'k_aco1', 'k_aco2'))))

    print('\n5. Lo que saldría con un premio que no informa de nada: 20 semillas, 24 min, el mensaje de la traza repetido 4 veces')
    print('   (de otro tramo del reloj, sin relación con la exploración) y el control con ese mensaje corrido 7,3 s, como en mapa6.sh.')
    print('   Pesos con recorte.  Es con lo que hay que comparar los apartados 2 a 4.')
    dop = np.maximum(tr[:, 1:3], 0.0)
    M24 = np.tile(dop / (dop + 0.5), (4, 1))

    def escribir(msg2, Es, hemi, lo, hi):
        A, w = PASO * msg2[:, hemi], np.zeros(Es.shape[1])
        for i in range(Es.shape[0]):
            w += A[i] * Es[i]
            np.clip(w, lo, hi, out=w)
        return w
    observado = {'mapa': 'observado: con el paseo de +0,76 a +0,83; premio-control +0,78 y +0,81; de lo que queda +0,34 y +0,55; explica del 57 al 69 %',
                 'tono': 'observado: con el paseo de +0,76 a +0,83; de lo que queda, premio-control +0,36 y +0,58'}
    for que, comun_de, hemi, lo, hi in (('mapa', CLAVE_MAPA, np.tile([0, 1], 80), -3.0, 2.0), ('tono', np.tile(np.arange(29), 2), np.repeat([0, 1], 29), -3.0, 3.0)):
        filas = []
        for semilla in range(1, 21):
            Es = exploracion(semilla, T_ON, MARCAS, comun_de, s=0.7) if que == 'mapa' else exploracion(semilla, T_ON, MARCAS, comun_de, mapa=False)
            p_s = Es.sum(0)
            wc, wa = escribir(M24, Es, hemi, lo, hi), escribir(np.roll(M24, 146, 0), Es, hemi, lo, hi)
            (rc, _), (ra, _) = resto(wc, p_s), resto(wa, p_s)
            filas.append((cos(wc, p_s), cos(wc, wa), cos(rc, ra), 100 * (1 - (rc @ rc) / (wc @ wc))))
        f = np.array(filas)
        print(f'   {que}: parecido con el paseo {f[:, 0].mean():+.2f} (de {f[:, 0].min():+.2f} a {f[:, 0].max():+.2f}); premio-control {f[:, 1].mean():+.2f} '
              f'(de {f[:, 1].min():+.2f} a {f[:, 1].max():+.2f}); de lo que queda, premio-control {f[:, 2].mean():+.2f} (de {f[:, 2].min():+.2f} a {f[:, 2].max():+.2f}); '
              f'el paseo explica el {f[:, 3].mean():.0f} % (del {f[:, 3].min():.0f} al {f[:, 3].max():.0f})')
        print(f'      {observado[que]}')

    print('\n6. ¿Dependía la dopamina de la traza de lo que se exploraba?  Lo escrito por el mensaje (menos su media) con la exploración')
    print('   de su semilla, frente a lo que escribiría con la de 200 semillas ajenas.  Percentil sin desfase; percentil del máximo con el')
    print('   mensaje hasta 4 s antes o después; cociente con la mediana ajena.  Sin relación, los percentiles caen en cualquier sitio.')
    M = dop / (dop + 0.5)
    mensajes = {'I y D': M - M.mean(0)}
    filas = frente_a_otras_semillas(mensajes, 1, 102000, CLAVE_MAPA, np.tile([0, 1], 80), {'mapa, pierna (72)': pierna, 'mapa, resto (88)': ~pierna}, s=0.7)
    filas.update(frente_a_otras_semillas(mensajes, 1, 102000, np.tile(np.arange(29), 2), np.repeat([0, 1], 29), {'tono (58)': np.ones(58, bool)}, mapa=False))
    for (_, g), (p0, pmax, cociente) in filas.items():
        print(f'   {g:18s}: percentil {p0:3.0f}; del máximo entre -4 y +4 s, {pmax:3.0f}; cociente {cociente:.2f}')


if __name__ == '__main__':
    main()
