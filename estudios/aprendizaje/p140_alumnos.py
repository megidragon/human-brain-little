# -*- coding: utf-8 -*-
"""P140. Lo que han aprendido los alumnos de la escuela de física, sacado de su carpeta para que quede en el repositorio.

Los alumnos no se versionan, porque llevan dentro el cerebro entero.  Aquí se guarda de cada uno cómo nació, qué practicó, sus exámenes y cómo han
cambiado sus microzonas.  No simula nada.

    python p140_alumnos.py ALUMNO [ALUMNO…] [salida=alumnos]
"""
import json
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))


def lineas(ruta):
    with open(ruta, encoding='utf-8') as f:
        return [json.loads(x) for x in f if x.strip()]


def resumen(nombre):
    carpeta = os.path.join(RAIZ, 'entrenamiento', 'alumnos', nombre)
    with open(os.path.join(carpeta, 'fisica.json'), encoding='utf-8') as f:
        r = json.load(f)
    pesos = {(p['etapa'], p['minutos']): p.get('musculos') or {} for p in lineas(os.path.join(carpeta, 'pesos.jsonl')) if 'etapa' in p}
    etapas = []
    for e in r['etapas']:
        p = e['practica']
        musculos = pesos.get((e['etapa'], round(e['minutos'], 2)), {})
        etapas.append(dict(
            etapa=e['etapa'], minutos=e['minutos'], practica=p and {k: p[k] for k in ('objetivo', 'minutos', 'repaso_min', 'ayuda')},
            examen={n: {k: v[k] for k in ('nota', 'notas', 'a_ciegas', 'aprueba', 'medidas')} for n, v in e['examen'].items()},
            cambio_microzonas=e.get('cambio_microzonas'), peso_de_las_fibras={m: x['peso'] for m, x in musculos.items()}))
    return dict({k: r.get(k) for k in ('guia', 'memoria', 'escala', 'semilla', 'control', 'eta', 'correa_callada', 'minutos', 'superados')}, etapas=etapas)


def main():
    nombres = [a for a in sys.argv[1:] if '=' not in a]
    op = dict(a.split('=', 1) for a in sys.argv[1:] if '=' in a)
    ruta = os.path.join(AQUI, 'datos', f'p140_{op.get("salida", "alumnos")}.json')
    todos = {}
    if os.path.exists(ruta):
        with open(ruta, encoding='utf-8') as f:
            todos = json.load(f)
    todos.update({n: resumen(n) for n in nombres})
    with open(ruta, 'w', encoding='utf-8') as f:
        json.dump(todos, f, ensure_ascii=False, indent=1)
    for n in nombres:
        print(n, ' · '.join(f'{e["minutos"]:g} min: ' + ', '.join(f'{k} {v["nota"]:.2f}' for k, v in e['examen'].items()) for e in todos[n]['etapas']))
    print(ruta)


if __name__ == '__main__':
    main()
