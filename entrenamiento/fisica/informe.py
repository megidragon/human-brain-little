# -*- coding: utf-8 -*-
"""
El informe de un alumno del simulador de física: `informe.md`, con las tablas, e `informe.png`, con la figura.

Cuenta por dónde va de la escalera, qué hizo solo en cada examen, cuánta ayuda necesita al practicar y cómo han cambiado sus pesos.
"""
import csv
import json
import os

import numpy as np

from ..alumno import ALUMNOS, num, tablas_de_pesos
from .escalera import DELANTE, Escalera
from .examen import varas

ARCHIVO = 'fisica.json'


def leer(nombre):
    """(carpeta, lo apuntado, las miradas a los pesos, los episodios de práctica) de un alumno."""
    from cerebro.registro import leer as leer_pesos
    carpeta = os.path.join(ALUMNOS, nombre)
    ruta = os.path.join(carpeta, ARCHIVO)
    if not os.path.exists(ruta):
        raise SystemExit(f'no hay ningún alumno «{nombre}» en esta escuela ({ruta})')
    with open(ruta, encoding='utf-8') as f:
        reg = json.load(f)
    practica, ruta = [], os.path.join(carpeta, 'practica.csv')
    if os.path.exists(ruta):
        with open(ruta, encoding='utf-8', newline='') as f:
            practica = [dict(x, **{k: float(x[k]) for k in ('minutos', 'segundos', 'ayuda', 'fuerza_del_maestro', 'nota')}) for x in csv.DictReader(f)]
    return carpeta, reg, leer_pesos(os.path.join(carpeta, 'pesos')), practica


def _examenes(reg, nombre):
    return [(k, e['examen'][nombre]) for k, e in enumerate(reg['etapas']) if nombre in e['examen']]


def _practicado(reg, nombre):
    return sum(e['practica']['minutos'] for e in reg['etapas'] if e['practica'] and e['practica']['objetivo'] == nombre)


def _estado(reg, o, ahora):
    if o.nombre in reg['superados']:
        return f'superado (minuto {num(reg["superados"][o.nombre], 0)})'
    if o is ahora:
        return '**practicando**'
    return 'aparcado' if o.nombre in reg['aparcados'] else 'por delante'


def _repartidas(pesos, n):
    """Como mucho n miradas a los pesos, de la primera a la última."""
    return pesos if len(pesos) <= n else [pesos[i] for i in np.unique(np.linspace(0, len(pesos) - 1, n).round().astype(int))]


def _tabla(filas):
    return ['| ' + ' | '.join(filas[0]) + ' |', '|' + '---|' * len(filas[0])] + ['| ' + ' | '.join(f) + ' |' for f in filas[1:]]


def texto(reg, pesos, figura):
    escalera, et = Escalera(reg), reg['etapas']
    ahora, sigue = escalera.toca(), escalera.por_delante()
    crianza = ', '.join(f'{k} `{str(reg[k])[:60]}{"…" if len(str(reg[k])) > 60 else ""}`' for k in ('guia', 'memoria', 'musculos') if reg.get(k))
    L = [f'# {reg["alumno"]}: cómo sube la escalera', '',
         f'Cerebro de partida: `{reg["plantilla"]}` (escala {reg["escala"]:g}, semilla {reg["semilla"]}{", " + crianza if crianza else ""}). '
         f'Creado el {reg["creado"]}. {num(reg["minutos"], 1)} minutos de práctica en el simulador de física.'
         + (' **Control: las microzonas del cerebelo no aprenden.**' if reg['control'] else ''), '',
         f'![Progreso y pesos]({figura})', '', '## Por dónde va', '',
         'Notas de 0 a 1, de exámenes que hace solo, sin premio y sin aprender. «De memoria» es lo que saca repitiendo los mismos movimientos '
         'con las cosas en otro sitio: si es igual de alta, no se entera de lo que tiene delante. «El experto» mueve los mismos músculos sabiendo lo que '
         'hay que hacer: es el techo.', '']
    filas = [['', 'Objetivo', 'Qué es', 'Cómo va', 'Practicado (min)', 'Antes', 'Ahora', 'De memoria', 'Se aprueba con', 'El experto']]
    todos = list(escalera)
    for i, (o, v) in enumerate(zip(todos, varas([o.examen for o in todos], medir=False)), 1):
        n = _examenes(reg, o.nombre)
        antes = n[0][1]['nota'] if n and not et[n[0][0]]['practica'] else None
        filas.append([str(i), o.nombre, o.titulo, _estado(reg, o, ahora), num(_practicado(reg, o.nombre), 0) if n else '', num(antes) if n else '',
                      num(n[-1][1]['nota']) if n else '', num(n[-1][1].get('a_ciegas')) if n else '', num(o.aprobado), num(v and v['experto'])])
    L += _tabla(filas)
    L += ['', '## Qué viene', '']
    if ahora is not None:
        L += [f'Ahora practica **{ahora.nombre}**. {ahora.ensena}', '']
    L += [f'{i}. **{o.nombre}** ({o.titulo}). {o.ensena}' for i, o in enumerate(sigue[:DELANTE], 1)]
    L += ['', '## Examen a examen', '']
    filas = [['Etapa', 'Minutos', 'Objetivo', 'Nota', 'Cada vez', 'De memoria', 'Aprueba', 'Cambio de las microzonas']]
    for e in et:
        for j, (n, r) in enumerate(e['examen'].items()):
            filas.append([e['etapa'] if j == 0 else '', num(e['minutos'], 1) if j == 0 else '', n, num(r['nota']), ' '.join(num(x) for x in r['notas']),
                          num(r.get('a_ciegas')), 'sí' if r['aprueba'] else f'no: {r["por_que_no"]}'.replace('.', ',') if r['por_que_no'] else 'no',
                          num(e.get('cambio_microzonas'), 3) if j == 0 else ''])
    L += _tabla(filas)
    con = [e for e in et if e['practica']]
    if con:
        L += ['', '## Cuánta ayuda necesita', '', 'En el primer episodio de cada etapa y en el último: qué parte del tiempo le ayuda el maestro, y con '
              'cuánta fuerza, en proporción a la que tiene cada músculo.', '']
        L += _tabla([['Etapa', 'Repaso (min)', 'Tiempo con ayuda', 'Fuerza del maestro', 'Nota al practicar']]
                    + [[e['etapa'], num(e['practica']['repaso_min'], 0)] + [' → '.join(num(x) for x in e['practica'][k])
                                                                            for k in ('ayuda', 'fuerza_del_maestro', 'nota')] for e in con])
    tasas = list(dict.fromkeys(k for e in et for k in e.get('tasas') or {}))
    if tasas:
        L += ['', '## Cuánto dispara cada parte en los exámenes', '', 'Hercios de media por neurona.', '']
        L += _tabla([['Etapa'] + tasas] + [[e['etapa']] + [num((e.get('tasas') or {}).get(k), 1) for k in tasas] for e in et])
    return L + (tablas_de_pesos(_repartidas(pesos, 8)) if pesos else [])


# ====================================================================== la figura
def _escalera(ax, reg, escalera, x):
    """Qué se practicó en cada momento, y cuándo se superó."""
    from ..figura_escuela import AZUL, REJILLA, TINTA, TINTA2, _limpio
    ahora = escalera.toca()
    vistos = [o for o in escalera if _examenes(reg, o.nombre)]
    sigue = [o for o in escalera.quedan() if o not in vistos][:DELANTE]
    filas = vistos + sigue
    fin = max(x[-1], 1.0)
    for i, o in enumerate(filas):
        ax.axhline(i, color=REJILLA, lw=1, zorder=0)
        for k, e in enumerate(reg['etapas']):
            if k and e['practica'] and e['practica']['objetivo'] == o.nombre:
                ax.barh(i, x[k] - x[k - 1], left=x[k - 1], height=0.42, color='#9dc8f7', edgecolor='white', linewidth=1.5, zorder=2)
        for k, r in _examenes(reg, o.nombre):
            ax.scatter(x[k], i, s=52, zorder=3, linewidth=1.8, color=AZUL if r['aprueba'] else 'white', edgecolor='white' if r['aprueba'] else AZUL)
        como = _estado(reg, o, ahora).replace('*', '')
        ax.annotate(como.split(' (')[0], (fin * 1.03, i), fontsize=9, color=TINTA if o.nombre in reg['superados'] or o is ahora else TINTA2, va='center',
                    fontweight='bold' if o is ahora else 'normal', annotation_clip=False)
    ax.set_yticks(range(len(filas)), [o.nombre for o in filas])
    ax.set_ylim(len(filas) - 0.4, -0.6)
    ax.set_xlim(-0.02 * fin, fin * 1.02)
    ax.set_title('La escalera', loc='left', fontsize=11.5, color=TINTA, fontweight='bold', pad=20)
    ax.text(0, 1.02, 'barra: cuándo practica; punto relleno: examen aprobado; punto hueco: suspenso', transform=ax.transAxes, fontsize=9, color=TINTA2,
            va='bottom')
    ax.set_xlabel('minutos de práctica', fontsize=9, color=TINTA2)
    ax.xaxis.set_major_formatter(lambda v, _: f'{v:g}'.replace('.', ','))
    _limpio(ax)


def _ayuda(ax, practica):
    """Qué parte del tiempo necesita al maestro, episodio a episodio."""
    from ..figura_escuela import AZUL, REJILLA, TINTA, TINTA2, _limpio
    x = np.array([p['minutos'] for p in practica])
    y = np.array([p['ayuda'] for p in practica])
    repaso = np.array([p['repaso'] in ('1', 'True') for p in practica], bool)
    ax.scatter(x[~repaso], y[~repaso], s=30, color=AZUL, edgecolor='white', linewidth=1, zorder=3, label='el objetivo')
    if repaso.any():
        ax.scatter(x[repaso], y[repaso], s=30, color='white', edgecolor=TINTA2, linewidth=1.2, zorder=2, label='repaso de lo superado')
        ax.legend(loc='upper right', fontsize=9, frameon=False, labelcolor=TINTA2, bbox_to_anchor=(1.0, 1.13), ncols=2, handletextpad=0.2, columnspacing=1.0)
    antes = None
    for p in practica:                                              # dónde cambia de objetivo
        if p['repaso'] in ('0', 'False') and p['objetivo'] != antes:
            ax.axvline(p['minutos'] - p['segundos'] / 60.0, color=REJILLA, lw=1.5, zorder=1)
            ax.annotate(p['objetivo'], (p['minutos'] - p['segundos'] / 60.0, 1.0), xycoords=('data', 'axes fraction'), xytext=(3, -3),
                        textcoords='offset points', fontsize=8.5, color=TINTA2, rotation=90, va='top')
            antes = p['objetivo']
    ax.set_ylim(-0.03, max(0.2, float(y.max()) * 1.45))              # con sitio para los nombres por encima de los puntos
    ax.set_title('Cuánta ayuda necesita', loc='left', fontsize=11.5, color=TINTA, fontweight='bold', pad=20)
    ax.text(0, 1.02, 'parte del tiempo que le ayuda el maestro, en cada episodio', transform=ax.transAxes, fontsize=9, color=TINTA2, va='bottom')
    ax.set_xlabel('minutos de práctica', fontsize=9, color=TINTA2)
    ax.yaxis.grid(True, color=REJILLA, lw=1)
    ax.set_axisbelow(True)
    for eje in (ax.xaxis, ax.yaxis):
        eje.set_major_formatter(lambda v, _: f'{v:g}'.replace('.', ','))
    _limpio(ax)


def dibujar(reg, pesos, practica, ruta):
    from ..figura_escuela import TINTA, dibujar_pesos, plt, progreso
    plt.rcParams['font.family'] = ['Segoe UI', 'DejaVu Sans']
    escalera, et = Escalera(reg), reg['etapas']
    x = np.array([e['minutos'] for e in et], float)
    vistos = [o for o in escalera if _examenes(reg, o.nombre)]
    columnas = 4
    nfil = int(np.ceil(len(vistos) / columnas))
    altos = [max(3.2, 0.34 * (len(vistos) + DELANTE) + 1.2), 3.3 * nfil] + ([6.3] if pesos else [])
    fig = plt.figure(figsize=(16.0, sum(altos)), facecolor='white', layout='constrained')
    fig.get_layout_engine().set(w_pad=0.12, h_pad=0.12, hspace=0.04, wspace=0.03)
    partes = fig.subfigures(len(altos), 1, height_ratios=altos)
    a = partes[0].subplots(1, 2, width_ratios=[1.15, 1.0])
    _escalera(a[0], reg, escalera, x)
    if practica:
        _ayuda(a[1], practica)
    else:
        a[1].axis('off')
    partes[0].suptitle(f'{reg["alumno"]}{" (control)" if reg["control"] else ""}: {num(reg["minutos"], 0)} minutos de práctica en el simulador de física',
                       x=0.01, ha='left', fontsize=12, color=TINTA)
    ejes = partes[1].subplots(nfil, columnas, squeeze=False).ravel()
    for ax, o in zip(ejes, vistos):
        n = _examenes(reg, o.nombre)
        progreso(ax, o.nombre, 'nota de cada examen, solo', x, {k: (r['nota'], r['notas']) for k, r in n},
                 [k for k, e in enumerate(et) if e['practica'] and e['practica']['objetivo'] == o.nombre], (o.aprobado, 'aprueba con'))
    for ax in ejes[len(vistos):]:
        ax.axis('off')
    if pesos:
        dibujar_pesos(partes[2], _repartidas(pesos, 16))
    fig.savefig(ruta, dpi=110, facecolor='white')
    plt.close(fig)


def informe(nombre, salida=None):
    """informe.md e informe.png, en la carpeta del alumno o con el nombre que diga `salida` (sin extensión)."""
    carpeta, reg, pesos, practica = leer(nombre)
    salida = salida or os.path.join(carpeta, 'informe')
    with open(salida + '.md', 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(texto(reg, pesos, os.path.basename(salida) + '.png')) + '\n')
    try:
        dibujar(reg, pesos, practica, salida + '.png')
    except ImportError as e:                          # sin matplotlib queda el texto
        print(f'(sin figura: {e})', flush=True)
    return salida + '.md'
