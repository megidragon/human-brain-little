# -*- coding: utf-8 -*-
"""
Experimento 5 · ¿Qué mantiene acompasados los dos hemisferios?

    python experimentos/hemisferios.py [escala] [segundos] [repeticiones]

En la red, el locus coeruleus, el núcleo tuberomamilar, las neuronas de orexina
y el pedunculopontino liberan su transmisor en los dos hemisferios.  En la
primera versión liberaban solo en el suyo y la red caía en una «vigilia de un
solo hemisferio».  Este experimento lo reproduce sobre el cerebro adulto actual,
con el cableado, el aprendizaje y la homeostasis congelados:

  - se devuelve a esos núcleos (a todos, o a uno solo) su liberación ipsilateral;
  - se cortan las fibras callosas y comisurales de la corteza («cerebro dividido»).

En cada condición se mide la asimetría entre el tálamo izquierdo y el derecho
y la correlación entre la actividad de las dos cortezas.
"""
import sys
import time
from collections import OrderedDict

import numpy as np

from comun import RESULTADOS, Banco, argumentos, escribir, guardar_json
from cerebro import Registro

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402

VIGILIA = OrderedDict([('locus coeruleus', ('NA', 'pon.lc.*.NA')), ('tuberomamilar', ('HIS', 'hpt.tmn.*.HIS')),
                       ('orexina', ('ORX', 'hpt.lh.*.ORX')), ('pedunculopontino', ('ACh', 'mes.ppn.*.ACh'))])
LECT = OrderedDict([('tálamo I', 'tal.*.I.TC'), ('tálamo D', 'tal.*.D.TC'),
                    ('corteza I', 'ctx.*.I.L23_IT ctx.*.I.L5_IT'), ('corteza D', 'ctx.*.D.L23_IT ctx.*.D.L5_IT')])


def lateralizar(c, sustancia, patron):
    """La liberación de `sustancia` desde las poblaciones `patron` pasa a ser ipsilateral:
    cada compartimento con lado recibe solo de las neuronas de su hemisferio (misma cantidad total)."""
    q, r = c.q, c.red
    s = q.s_idx[sustancia]
    col = {int(i): j for j, i in enumerate(q.fuentes)}
    ids = [r.idx[n] for n in r.buscar(patron)]
    for (_, h), comp in q.c_idx.items():
        if h == 'M':
            continue
        fila = q.M[s * q.NC + comp]
        mismos = [col[i] for i in ids if r.pobs[i].hemisferio == h]
        otros = [col[i] for i in ids if r.pobs[i].hemisferio not in (h, 'M')]
        total = fila[mismos].sum() + fila[otros].sum()
        if total > 0 and mismos and fila[mismos].sum() > 0:
            fila[mismos] *= total / fila[mismos].sum()
            fila[otros] = 0.0


def callosas(c):
    """Índices de las proyecciones de la corteza de un hemisferio a la del otro."""
    r = c.red
    out = []
    for q in range(len(r.pr_src)):
        a, b = r.nombres[r.pr_src[q]].split('.'), r.nombres[r.pr_dst[q]].split('.')
        if a[0] == 'ctx' and b[0] == 'ctx' and a[2] != b[2]:
            out.append(q)
    return np.array(out, np.int64)


def condicion(B, M0, ipsi=(), cortar=False, segundos=8.0, placebo=0):
    c = B.reponer(placebo=placebo)
    c.q.M[...] = M0
    c.red.pr_gan[:] = 1.0
    for nombre in ipsi:
        lateralizar(c, *VIGILIA[nombre])
    cortadas = 0
    if cortar:
        qs = callosas(c)
        c.red.pr_gan[qs] = 0.0
        cortadas = int(c.red.pr_nsin[qs].sum())
    reg = Registro(c, LECT)
    asim, fin = [], None
    for _ in range(int(round(segundos * 2))):
        m = c.medir(500)
        i, d = m.tasa(LECT['tálamo I']), m.tasa(LECT['tálamo D'])
        asim.append((i - d) / max(0.1, i + d))
        fin = m
    reg.cerrar()
    k = len(reg.t) - len(reg.t) % 10

    def bloques(x):                        # ventanas de 100 ms
        return x[:k].reshape(-1, 10).mean(1)

    xi, xd = bloques(reg.tasas['corteza I']), bloques(reg.tasas['corteza D'])
    asim = np.array(asim)
    c.q.M[...] = M0
    c.red.pr_gan[:] = 1.0
    return dict(asim_media=float(np.abs(asim).mean()), asim_max=float(np.abs(asim).max()),
                talamo=(fin.tasa(LECT['tálamo I']), fin.tasa(LECT['tálamo D'])),
                corteza=(fin.tasa(LECT['corteza I']), fin.tasa(LECT['corteza D'])),
                na=(fin.nivel('NA', hemisferio='I'), fin.nivel('NA', hemisferio='D')),
                correlacion=float(np.corrcoef(xi, xd)[0, 1]), cortadas=cortadas,
                t=(reg.t - reg.t[0]).tolist(), serie_i=reg.tasas['tálamo I'].tolist(),
                serie_d=reg.tasas['tálamo D'].tolist())


def main():
    escala = argumentos(0.05)
    segundos = float(sys.argv[2]) if len(sys.argv) > 2 else 8.0
    rep = int(sys.argv[3]) if len(sys.argv) > 3 else 3
    t0 = time.time()
    B = Banco(escala)
    c = B.c
    M0 = c.q.M.copy()
    todos = tuple(VIGILIA)
    conds = OrderedDict([
        ('la red tal como es (núcleos de la vigilia bilaterales)', dict()),
        ('sin fibras callosas ni comisurales en la corteza', dict(cortar=True)),
        ('solo el locus coeruleus ipsilateral', dict(ipsi=('locus coeruleus',))),
        ('los cuatro núcleos de la vigilia ipsilaterales', dict(ipsi=todos)),
        ('los cuatro ipsilaterales y sin fibras callosas', dict(ipsi=todos, cortar=True)),
    ])
    res = OrderedDict()
    for nombre, kw in conds.items():
        res[nombre] = [condicion(B, M0, segundos=segundos, placebo=k, **kw) for k in range(rep)]
        a = np.mean([x['asim_media'] for x in res[nombre]])
        print(f'{nombre}: asimetría media {a:.2f} | {time.time() - t0:.0f} s', flush=True)

    # ------------------------------------------------ figura: primera repetición de cada condición
    suf = f'{escala:g}'
    fig, ax = plt.subplots(1, len(conds), figsize=(4.0 * len(conds), 3.4), sharey=True)
    for a, (nombre, rr) in zip(ax, res.items()):
        x = rr[0]
        t = np.array(x['t'])
        k = len(t) - len(t) % 10
        tb = t[:k].reshape(-1, 10).mean(1)
        a.plot(tb, np.array(x['serie_i'])[:k].reshape(-1, 10).mean(1), color='C0', label='tálamo izquierdo')
        a.plot(tb, np.array(x['serie_d'])[:k].reshape(-1, 10).mean(1), color='C3', label='tálamo derecho')
        a.set_title(nombre, fontsize=8)
        a.set_xlabel('tiempo (s)')
    ax[0].set_ylabel('tasa (Hz)')
    ax[0].legend(fontsize=7)
    fig.tight_layout()
    fig.savefig(f'{RESULTADOS}/hemisferios_{suf}.png', dpi=110)
    plt.close(fig)

    def media(nombre, clave, i=None):
        v = [x[clave] if i is None else x[clave][i] for x in res[nombre]]
        return float(np.mean(v))

    L = [f'# Equilibrio entre hemisferios · escala {escala:g}', '',
         f'Red de {c.red.N:,} neuronas'.replace(',', '.') + '. Cableado, aprendizaje y homeostasis congelados; cada '
         f'condición parte del mismo cerebro adulto y dura {segundos:g} s. '
         + (f'Media de {rep} repeticiones con distinta realización del ruido de fondo.' if rep > 1
            else 'Una sola repetición por condición.'), '',
         'La **asimetría** es |I − D| / (I + D) de la tasa del tálamo de relevo, en ventanas de 500 ms (0 = '
         'hemisferios iguales; 1 = uno de los dos callado). La **correlación** es la de la tasa de las piramidales '
         'de las dos cortezas en ventanas de 100 ms.', '',
         '| Condición | Asimetría media | Asimetría máxima | Tálamo al final, I / D (Hz) | Corteza al final, I / D (Hz) '
         '| Noradrenalina al final, I / D | Correlación entre cortezas |',
         '|---|---:|---:|---:|---:|---:|---:|']
    for nombre in conds:
        L.append(f"| {nombre} | {media(nombre, 'asim_media'):.2f} | {max(x['asim_max'] for x in res[nombre]):.2f} | "
                 f"{media(nombre, 'talamo', 0):.1f} / {media(nombre, 'talamo', 1):.1f} | "
                 f"{media(nombre, 'corteza', 0):.2f} / {media(nombre, 'corteza', 1):.2f} | "
                 f"{media(nombre, 'na', 0):.2f} / {media(nombre, 'na', 1):.2f} | {media(nombre, 'correlacion'):+.2f} |")
    n_base, n_call, n_lc, n_cuatro, _ = list(conds)
    cort = f"{res[n_call][0]['cortadas']:,}".replace(',', '.')
    a0, a_call, a_lc, a4 = (media(k, 'asim_media') for k in (n_base, n_call, n_lc, n_cuatro))
    r0, r_call, r4 = (media(k, 'correlacion') for k in (n_base, n_call, n_cuatro))
    m4 = max(x['asim_max'] for x in res[n_cuatro])
    if m4 >= 0.6:
        alcance = 'En alguna ventana uno de los dos hemisferios queda casi callado.'
    elif a4 > a0 + 0.05:
        alcance = ('En este cerebro, que maduró con la liberación bilateral, el desequilibrio es parcial; en la red que '
                   'maduró con la liberación ipsilateral llegaba a apagar un hemisferio (`docs/NEUROQUIMICA.md`).')
    else:
        alcance = 'En esta simulación el desequilibrio no llega a distinguirse del de la red sin tocar.'
    if abs(a_call - a0) < 0.03:
        callosas_txt = 'No son lo que mantiene equilibrados los hemisferios en esta red'
        callosas_txt += ('; sí aportan parte de su sincronía rápida.' if r0 - r_call > 0.05
                         else ', y tampoco cambian de forma apreciable su sincronía.')
    else:
        callosas_txt = 'En esta simulación sí cambian el equilibrio entre los hemisferios.'
    L += ['', f'![hemisferios](hemisferios_{suf}.png)', '',
          '*Tasa del tálamo izquierdo y derecho en la primera repetición de cada condición.*', '',
          '## Lectura', '',
          f'- **Núcleos de la vigilia.** Con los cuatro liberando solo en su lado, la asimetría media del tálamo pasa '
          f'de {a0:.2f} a {a4:.2f} (máxima {m4:.2f}) y la correlación entre cortezas de {r0:+.2f} a {r4:+.2f}; con '
          f'solo el locus coeruleus ipsilateral la asimetría es {a_lc:.2f}. {alcance}',
          '- **Interpretación.** Con liberación ipsilateral cada hemisferio cierra su propio bucle de realimentación '
          'positiva (corteza → locus coeruleus → noradrenalina → tálamo y corteza más excitables), mientras que el '
          'freno lento de la red, la adenosina, es común a los dos: estabiliza la suma de los dos hemisferios, no '
          'su diferencia.',
          f'- **Fibras callosas.** Cortarlas ({cort} sinapsis) deja la asimetría en {a_call:.2f} (frente a {a0:.2f}) '
          f'y la correlación entre cortezas en {r_call:+.2f} (frente a {r0:+.2f}). {callosas_txt}',
          '- La media entre repeticiones de las tasas finales puede ocultar la asimetría (unas veces gana un lado y '
          'otras el otro); por eso se da la asimetría en valor absoluto.', '']
    ruta = escribir(f'hemisferios_{suf}.md', '\n'.join(L))
    for rr in res.values():
        for x in rr:
            for k in ('t', 'serie_i', 'serie_d'):
                x.pop(k)
    guardar_json(f'hemisferios_{suf}.json', dict(escala=escala, segundos=segundos, repeticiones=rep, condiciones=res))
    print(f'Informe: {ruta} | {time.time() - t0:.0f} s reales', flush=True)


if __name__ == '__main__':
    main()
