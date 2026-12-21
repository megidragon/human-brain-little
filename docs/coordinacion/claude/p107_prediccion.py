# -*- coding: utf-8 -*-
"""¿Está en el mapa y en el tono la mejora de avance del par original de ruido 2?  Cuentas previas a las recargas de P107.

Lee, sin modificarlos, los cuatro ensayos originales de P106.  No simula ningún cerebro.  Encargo 0008 de Codex.

    python3 docs/coordinacion/claude/p107_prediccion.py docs/coordinacion/ensayos/2112 > docs/coordinacion/claude/resultados/p107_prediccion.txt

Idea.  Durante el entrenamiento lo que actúa sobre el cuerpo no es el peso aprendido w sino w más la exploración, y la
exploración se conoce (exploracion_semilla.py).  Si tener unos pesos v diera más avance, también lo daría que la
exploración apuntase hacia v.  Para cada v se mide p(t) = exploración(t) · v / (v · v), que vale 1 cuando la exploración
equivale a tener v entero, y se ajusta avance de 4 s = a + b · p.  15 · b es lo que cambiaría el avance, en m/min, por
tener v, si la respuesta fuera lineal.  La incertidumbre sale de correr el avance en círculo más de 20 s.
Se usa el ensayo compañero (el acoplado para los pesos del contingente y al revés) para que las gotas del propio
ensayo, que siguen al avance y escriben esos pesos, no fabriquen la relación.
"""
import json
from pathlib import Path
import sys

import numpy as np

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from exploracion_semilla import CLAVE_MAPA, PASO, cos, exploracion, frente_a_otras_semillas  # noqa: E402
from p106_exploracion import HEMI, ZONA_TONO, exploraciones, leer  # noqa: E402
from premio_giro import TIC, ventanas  # noqa: E402


def pendiente(adv, p):
    """Pendiente de adv sobre p, su desviación por desfases circulares de más de 20 s y el percentil de la observada."""
    a, q = adv - adv.mean(), p - p.mean()
    n = a.size
    c = np.fft.irfft(np.fft.rfft(a) * np.conj(np.fft.rfft(q)), n=n) / (q @ q)      # c[L]: pendiente con el avance corrido L
    lejos = c[400:n - 400]
    return float(c[0]), float(lejos.std()), float(100 * (lejos < c[0]).mean())


def main(carpeta):
    orden = json.loads((AQUI / 'resultados' / 'orden_mapa_w1.json').read_text(encoding='utf-8'))['conexiones']
    pierna = np.array([c['pierna'] for c in orden])
    D = {(m, i): leer(carpeta / f'original_{m}{i}.npz') for i in (1, 2) for m in ('con', 'aco')}
    pre, entrena, lavado, post = D['con', 1]['meta']['fases_tics']
    fin = pre + entrena
    print('1. Avance en el rumbo, m/min, por minuto (referencia, 5 de entrenamiento, 10 s de lavado, evaluación) y por tramos de 10 s de la evaluación')
    for (m, i), d in D.items():
        av = d['av']
        mins = [60 * av[a:a + 1200].sum() / 60 for a in range(0, fin, 1200)]
        ev = av[fin + lavado:]
        t = d['t'], d['x'], d['z'], d['rumbo']
        giro = np.diff(np.unwrap(np.radians(d['rumbo']))) * 180 / np.pi
        print(f'   {m}{i}: ' + ' '.join(f'{v:+6.2f}' for v in mins) + f' | lavado {60 * av[fin:fin + lavado].sum() / 10:+6.2f} | evaluación {ev.sum():+6.2f}'
              f'   por 10 s: ' + ' '.join(f'{6 * ev[a:a + 200].sum():+5.1f}' for a in range(0, post, 200))
              + f'   | camino {np.abs(ev).sum():.1f} m, atrás {100 * -ev[ev < 0].sum() / np.abs(ev).sum():.0f} %, giro neto {giro[fin + lavado:].sum() / 360:+.2f} vueltas')
    print('   Dispersión de un minuto sin premio (P105, 3 min por ruido): 1,10 2,88 1,62 y 3,36 1,52 0,20 m/min')

    print('\n2. Los pesos del par: parecido y tamaño de la diferencia (raíz de la media de cuadrados)')
    for i in (1, 2):
        for que in ('mapa', 'tono'):
            c, a = D['con', i][que][-1], D['aco', i][que][-1]
            extra = f' (pierna {cos(c[pierna], a[pierna]):+.2f}, resto {cos(c[~pierna], a[~pierna]):+.2f})' if que == 'mapa' else ''
            print(f'   ruido {i}, {que}: parecido premio-control {cos(c, a):+.2f}{extra}; tamaño premio {np.sqrt((c ** 2).mean()):.2f}, control {np.sqrt((a ** 2).mean()):.2f}, '
                  f'diferencia {np.sqrt(((c - a) ** 2).mean()):.2f}')
    for que in ('mapa', 'tono'):
        print(f'   {que}: parecido entre ruidos, premio 1 - premio 2 {cos(D["con", 1][que][-1], D["con", 2][que][-1]):+.2f}; '
              f'de las diferencias premio - control {cos(D["con", 1][que][-1] - D["aco", 1][que][-1], D["con", 2][que][-1] - D["aco", 2][que][-1]):+.2f}')

    print('\n3. ¿Da más avance que la exploración apunte hacia unos pesos?  15 · b = cambio de avance (m/min) por tener esos pesos, si fuera lineal.')
    print('   Entre paréntesis, la desviación por desfases y el percentil de lo observado.  La subida que hay que explicar con ruido 2 es de +5,9 m/min.')
    suma = {}
    for i in (1, 2):
        for m, otro in (('aco', 'con'), ('con', 'aco')):
            d = D[m, i]
            E = exploraciones(d)
            adv = ventanas(d['x'], d['z'], d['rumbo'], d['av'])['p95'][pre:fin]
            juegos = (('pesos del compañero', D[otro, i]), ('pesos propios (sesgado: las gotas siguen al avance)', d),)
            for nombre, de in juegos:
                celdas = []
                for que, mk in (('mapa', np.ones(160, bool)), ('mapa pierna', pierna), ('tono', np.ones(58, bool))):
                    k = 'tono' if que == 'tono' else 'mapa'
                    v = de[k][-1][mk]
                    b, s, pct = pendiente(adv, E[k][:, mk] @ v / (v @ v))
                    celdas.append(f'{que} {15 * b:+5.1f} (±{15 * s:.1f}; {pct:.0f})')
                    if nombre.startswith('pesos del') and que != 'mapa pierna':
                        suma.setdefault((m, i), []).append((15 * b, 15 * s))
                print(f'   {m}{i}, {nombre:52s}: ' + ';  '.join(celdas))
            # la diferencia premio - control del par, que es lo que distingue a los dos cerebros en mapa y tono
            celdas = []
            for k in ('mapa', 'tono'):
                v = D['con', i][k][-1] - D['aco', i][k][-1]
                b, s, pct = pendiente(adv, E[k] @ v / (v @ v))
                celdas.append(f'{k} {15 * b:+5.1f} (±{15 * s:.1f}; {pct:.0f})')
            print(f'   {m}{i}, {"diferencia premio - control del par":52s}: ' + ';  '.join(celdas))
    print('\n4. Predicción lineal de lo que aportan mapa y tono juntos (pesos del compañero, medido en el otro ensayo del par)')
    for (m, i), v in suma.items():
        tot, sig = sum(x for x, _ in v), float(np.sqrt(sum(s * s for _, s in v)))
        de = 'con' if m == 'aco' else 'aco'
        print(f'   pesos de {de}{i}, medidos en el entrenamiento de {m}{i}: {tot:+.1f} m/min (±{sig:.1f})')

    print('\n5. Aviso sobre el apartado 3: los dos ensayos de un par comparten ruido y exploración, y su avance puede ir a la par')
    print('   aunque la exploración no mande.  Parecido entre el juez de 4 s del premio y el del control durante el entrenamiento, por minuto:')
    J = {k: ventanas(d['x'], d['z'], d['rumbo'], d['av'])['p95'][pre:fin] for k, d in D.items()}
    for i in (1, 2):
        print(f'   ruido {i}: todo {np.corrcoef(J["con", i], J["aco", i])[0, 1]:+.2f};  por minuto ' +
              ' '.join(f'{np.corrcoef(J["con", i][a:a + 1200], J["aco", i][a:a + 1200])[0, 1]:+.2f}' for a in range(0, entrena, 1200)))

    print('\n6. Lo que hace una gota con el avance: avance medio (m/min) en tramos alrededor de cada gota, menos el avance medio del entrenamiento.')
    print('   En el acoplado la gota no depende de lo que hacía el cuerpo, así que lo que venga después es efecto de la gota.')
    tramos = ((-16, -8), (-8, -4), (-4, 0), (0, 2), (2, 4), (4, 8), (8, 16), (16, 30))
    for (m, i), d in D.items():
        av, g = d['av'], d['gotas']
        base = 60 * av[pre:fin].mean() / TIC
        celdas = []
        for a, b in tramos:
            v = [av[k + 1 + round(a / TIC):k + 1 + round(b / TIC)].mean() for k in g if k + 1 + round(a / TIC) >= pre and k + 1 + round(b / TIC) <= fin]
            celdas.append(f'{a:+d} a {b:+d} s {60 * np.mean(v) / TIC - base:+5.1f}')
        print(f'   {m}{i} ({g.size} gotas, media {base:+.2f}): ' + ';  '.join(celdas))

    print('\n7. ¿Mueve la exploración el avance?  El juez de 4 s (menos su media) frente a la exploración de su semilla y a la de 200 ajenas:')
    print('   percentil sin desfase; percentil del máximo entre -4 y +4 s; cociente con la mediana ajena.  «común» = media del premio y su control.')
    for i in (1, 2):
        meta = D['con', i]['meta']
        t_on = int(meta['t0_ms']) + 50 * pre
        msgs = {'premio': J['con', i], 'control': J['aco', i], 'común': (J['con', i] + J['aco', i]) / 2}
        msgs = {k: np.stack([v - v.mean()] * 2, 1) for k, v in msgs.items()}
        f = frente_a_otras_semillas(msgs, i, t_on, CLAVE_MAPA, HEMI['mapa'], {'mapa pierna': pierna, 'mapa resto': ~pierna}, s=0.7)
        f.update(frente_a_otras_semillas(msgs, i, t_on, ZONA_TONO, HEMI['tono'], {'tono': np.ones(58, bool)}, mapa=False))
        for (k, g_), (p0, pmax, coc) in sorted(f.items()):
            print(f'   ruido {i}, {k:8s}, {g_:11s}: percentil {p0:3.0f}; del máximo {pmax:3.0f}; cociente {coc:.2f}')

    print('\n8. El apartado 3 sin la trampa del 5.  La misma cuenta (pesos hechos con el mensaje aplicado y sin recorte: los del premio, los del control')
    print('   y su resta, que es lo que distingue a los dos cerebros del par), con la')
    print('   exploración verdadera y con la de 200 semillas ajenas puesta en los dos sitios: en los pesos y en la proyección.  Si el avance')
    print('   y las gotas del compañero solo coinciden en el tiempo, sale lo mismo con cualquier exploración.  Si la exploración manda, la')
    print('   verdadera se separa de las ajenas.  15 · b en m/min; entre paréntesis, media y desviación de las ajenas, y percentil.')

    def b15(adv, E, msg, hemi):
        v = (msg[:, hemi] * E).sum(0)
        q = E @ v / (v @ v)
        a, q = adv - adv.mean(), q - q.mean()
        return 15 * float(a @ q / (q @ q))                 # p vale 1 cuando la exploración equivale a tener esos pesos enteros

    predicho = {}
    for i in (1, 2):
        meta = D['con', i]['meta']
        t_on = int(meta['t0_ms']) + 50 * pre
        ap = {m: PASO * D[m, i]['traza'][:, 3] for m in ('con', 'aco')}
        fuentes = {'con': ap['con'], 'aco': ap['aco'], 'con - aco': ap['con'] - ap['aco']}
        casos = [(m, f, que) for m in ('aco', 'con') for f in fuentes for que in ('mapa', 'tono')]

        def todos(semilla):
            E = {'mapa': exploracion(semilla, t_on, entrena, CLAVE_MAPA, s=0.7), 'tono': exploracion(semilla, t_on, entrena, ZONA_TONO, mapa=False)}
            return [b15(J[m, i], E[que], fuentes[f], HEMI[que]) for m, f, que in casos]
        propio = todos(i)
        ajenos = np.array([todos(o) for o in range(1001, 1201)])
        for j, (m, f, que) in enumerate(casos):
            print(f'   ruido {i}, pesos de {f:9s} medidos en {m}{i}, {que}: {propio[j]:+6.1f}  (ajenas {ajenos[:, j].mean():+5.1f} ± {ajenos[:, j].std():.1f}; percentil {100 * (ajenos[:, j] < propio[j]).mean():3.0f})')
            predicho.setdefault((i, f, m), []).append((propio[j] - ajenos[:, j].mean(), ajenos[:, j].std()))
    print('   Lo que aportarían mapa y tono juntos, descontada la coincidencia en el tiempo (propia menos media ajena), si fuera lineal:')
    for (i, f, m), v in predicho.items():
        tot, sig = sum(x for x, _ in v), float(np.sqrt(sum(s_ * s_ for _, s_ in v)))
        print(f'   ruido {i}, pesos de {f:9s} medidos en {m}{i}: {tot:+6.1f} m/min (±{sig:.1f}; {tot / sig:+.1f} desviaciones)')

    print('\n9. Vigilia media en la referencia, el último minuto de entrenamiento y la evaluación')
    for (m, i), d in D.items():
        v = d['vigilia']
        print(f'   {m}{i}: {v[:pre].mean():.3f}  {v[fin - 1200:fin].mean():.3f}  {v[fin + lavado:].mean():.3f}')

if __name__ == '__main__':
    main(Path(sys.argv[1]))
