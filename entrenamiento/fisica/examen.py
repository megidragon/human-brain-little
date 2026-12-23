# -*- coding: utf-8 -*-
"""
Exámenes: qué hace el alumno solo, y qué vale esa nota.

En un examen el maestro no toca nada de lo que se aprende (α = 0), no hay premio y el cerebro no cambia.  Las situaciones
son siempre las mismas, para poder comparar, y en la práctica no salen nunca.

Una nota sola engaña.  Al lado van otras, en las mismas situaciones:

    nadie      la de un cuerpo que no hace nada: lo que regala la lección
    experto    la de quien sabe qué hay que hacer y lo hace con los mismos músculos: si él no puede, el examen es imposible
    a ciegas   la de repetir los movimientos del alumno con las cosas en otro sitio: lo que se saca moviéndose igual, sin
               enterarse de lo que hay delante
    antes      la del mismo cerebro antes de practicar (la apunta la escuela)

`juzgar` dice si se aprueba.
"""
import ast
import atexit
import functools
import hashlib
import json
import os
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor, as_completed

import numpy as np

from ..alumno import escribir_json
from . import lecciones
from .alumnos import Relajado, Repetidor, en_fila
from .enlace import CARPETA
from .escena import Escena, leer_experimento
from .experto import Experto
from .leccion import Clase, Leccion
from .lecciones import LECCIONES
from .maestro import Cuerpo

SITUACIONES = (101, 102, 103)    # las de los exámenes; cada lección usa las primeras `situaciones`
MARGEN = 0.15                    # lo que tiene que sacarle a moverse a ciegas, y a no hacer nada
REGALA = 0.2                     # un examen en el que un cuerpo inerte saca más que esto no sirve
AQUI = os.path.dirname(os.path.abspath(__file__))
VARAS = os.path.join(AQUI, 'varas.json')


@functools.lru_cache(maxsize=None)
def cuerpo_de(escena):
    """El cuerpo de una escena, con su geometría y sus motores."""
    return Cuerpo(leer_experimento(escena)['modelo'])


def preparar(leccion, semilla, dificultad=None):
    """Una lección lista para darla.  La semilla decide dónde está cada cosa."""
    L = LECCIONES[leccion]
    return L(cuerpo_de(L.escena), np.random.default_rng(semilla), **(dificultad or {}))


def vivir(leccion, alumno, ayuda=0.0, semilla=1, dificultad=None, segundos=None, apuntes=None, **escena):
    """Da una lección entera, de principio a fin, y cuenta lo que salió.

    segundos   lo que dura (por omisión, un examen: los segundos o los intentos que diga la lección)
    ayuda, apuntes   ver `leccion.Clase`;  escena   más opciones de `Escena`"""
    le = preparar(leccion, semilla, dificultad)
    escena = dict(segundos=segundos or le.segundos, intentos=None if segundos else le.intentos, semilla=semilla, **escena)
    with Escena(le.escena, cambios=le.cambios(), **escena) as e:
        return Clase(e, le.c, le, alumno, ayuda, apuntes).vivir()


def _con_movimientos(leccion, alumno, semilla, dificultad, **escena):
    """Vive un examen y guarda además lo que ordenó el alumno, intento a intento, para un `Repetidor`."""
    intentos = []

    def apunta(m, le, accion, alfa):
        if m.empieza or not intentos:
            intentos.append([])
        intentos[-1].append(en_fila(accion))
    return vivir(leccion, alumno, 0.0, semilla, dificultad, apuntes=apunta, **escena), [np.array(x) for x in intentos]


# ====================================================================== lo que no necesita un cerebro va en otros procesos
_procesos = None


def aparte(funcion, *a, **k):
    """Pide un trabajo a otro proceso.  Las pruebas sin cerebro solo usan la CPU, y así van varias a la vez."""
    global _procesos
    if _procesos is None:
        _procesos = ProcessPoolExecutor(max_workers=max(1, min(6, (os.cpu_count() or 2) // 2)))
        atexit.register(_procesos.shutdown, cancel_futures=True)
    return _procesos.submit(funcion, *a, **k)


def _nadie(leccion, semilla, dificultad):
    return vivir(leccion, Relajado(), 0.0, semilla, dificultad)


def _maestro(leccion, semilla, dificultad):
    return vivir(leccion, Relajado(), 1.0, semilla, dificultad)


def _experto(leccion, semilla, dificultad):
    return _con_movimientos(leccion, Experto(cuerpo_de(LECCIONES[leccion].escena)), semilla, dificultad)


def _a_ciegas(leccion, semilla, dificultad, movimientos):
    return vivir(leccion, Repetidor(movimientos), 0.0, semilla, dificultad)


def _cruzar(leccion, dificultad, sit, movimientos):
    """Lo que se hizo en cada situación, repetido en otra."""
    return [aparte(_a_ciegas, leccion, sit[i], dificultad, movimientos[i - 1]) for i in range(len(sit))] if len(sit) > 1 else []


def media(notas):
    return round(float(np.mean([r['nota'] for r in notas])), 4)


def situaciones(leccion):
    return SITUACIONES[:LECCIONES[leccion].situaciones]


def vara(leccion, dificultad=None):
    """Con qué se mide una nota: lo que sacan en ese examen un cuerpo inerte, el maestro llevando el cuerpo (si es que tiene algo que
    llevar), el experto, y los movimientos del experto repetidos a ciegas.

    Devuelve algo que espera: `vara(…)()` es {'nadie': …, 'maestro': …, 'experto': …, 'a_ciegas': …}."""
    sit = situaciones(leccion)
    quienes = [_nadie, _experto] + [_maestro] * bool(LECCIONES[leccion].aprende)
    pedidos = [[aparte(f, leccion, s, dificultad) for s in sit] for f in quienes]

    def espera():
        nadie, experto, *maestro = [[p.result() for p in ps] for ps in pedidos]
        copias = _cruzar(leccion, dificultad, sit, [mov for _, mov in experto])
        v = dict(nadie=media(nadie), experto=media([r for r, _ in experto]))
        if maestro:
            v['maestro'] = media(maestro[0])
        if copias:
            v['a_ciegas'] = media([p.result() for p in copias])
        return v
    return espera


def _codigo(archivo, sobran=()):
    """Lo que hace un archivo de esta carpeta: su código sin comentarios ni explicaciones, y sin las clases que sobran."""
    with open(os.path.join(AQUI, f'{archivo}.py'), encoding='utf-8') as f:
        arbol = ast.parse(f.read())
    arbol.body = [x for x in arbol.body if getattr(x, 'name', None) not in sobran]
    for x in ast.walk(arbol):
        if isinstance(x, (ast.Module, ast.ClassDef, ast.FunctionDef)) and ast.get_docstring(x, clean=False) is not None:
            del x.body[0]
    return ast.dump(arbol)


@functools.lru_cache(maxsize=None)
def _huella(leccion):
    """La de todo lo que decide lo que sale en un examen sin cerebro: si cambia algo, hay que volver a medir.  Las demás lecciones y las
    demás escenas no cuentan, y así se pueden añadir otras sin medir esta de nuevo."""
    L = LECCIONES[leccion]
    sobran = {c.__name__ for c in vars(lecciones).values() if isinstance(c, type) and issubclass(c, Leccion) and not issubclass(L, c)}
    e = leer_experimento(L.escena)
    partes = [_codigo(x, sobran) for x in ('escena', 'modelo', 'maestro', 'leccion', 'lecciones', 'experto')]
    partes.append(json.dumps({k: v for k, v in e.items() if k not in ('nombre', 'descripcion')}, sort_keys=True)
                  .replace(os.path.normpath(CARPETA).replace(os.sep, '/'), ''))
    for ruta in (e['modelo'], e['control']['nervios'], *(x['modelo'] for x in e.get('agrega', ()))):
        with open(ruta, encoding='utf-8') as f:
            partes.append(f.read())
    return hashlib.sha1('\n'.join(partes).encode()).hexdigest()[:12]


def varas(examenes, medir=True, otra_vez=False, al_llegar=None):
    """La vara de cada (lección, dificultad), por orden.  Se guardan en `varas.json`, y valen mientras no cambien ni la lección ni su
    escena.

    medir       si falta alguna, la mide.  Si no, queda None
    otra_vez    las mide todas, aunque ya lo estén: hace falta si lo que ha cambiado es el simulador
    al_llegar   función(lección, dificultad, vara), que se llama según se van teniendo"""
    guardadas = {}
    if os.path.exists(VARAS):
        with open(VARAS, encoding='utf-8') as f:
            guardadas = json.load(f)
    clave = {i: f'{leccion} {json.dumps(dificultad, sort_keys=True)}' for i, (leccion, dificultad) in enumerate(examenes)}

    def buena(i):
        v = guardadas.get(clave[i])
        return v if v and v['huella'] == _huella(examenes[i][0]) else None
    faltan = {clave[i]: i for i in clave if otra_vez or not buena(i)} if medir else {}
    for i in clave:
        if al_llegar and clave[i] not in faltan and buena(i):
            al_llegar(*examenes[i], buena(i))
    if faltan:
        aparte(int)                                    # los procesos se crean aquí, y no en los hilos que esperan
        with ThreadPoolExecutor(3) as hilos:           # tres a la vez ya ocupan todos los procesos, y así se van guardando
            pedidas = {hilos.submit(lambda x=examenes[i]: vara(*x)()): i for i in faltan.values()}
            for p in as_completed(pedidas):
                i = pedidas[p]
                guardadas[clave[i]] = dict(p.result(), huella=_huella(examenes[i][0]))
                escribir_json(VARAS, dict(sorted(guardadas.items())))
                if al_llegar:
                    al_llegar(*examenes[i], guardadas[clave[i]])
    return [buena(i) for i in clave]


def problemas(v, aprobado, depende):
    """Por qué un examen no sirve, dada su vara.  Vacío, si sirve."""
    out = []
    if v['nadie'] > REGALA:
        out.append(f'un cuerpo que no hace nada saca {v["nadie"]:.2f}')
    for q in ('maestro', 'experto'):
        if q in v and v[q] < aprobado:
            out.append(f'el {q} solo saca {v[q]:.2f}, y se aprueba con {aprobado:.2f}')
    if depende and v.get('a_ciegas', 0.0) > aprobado - MARGEN:
        out.append(f'de memoria, sin mirar dónde está cada cosa, se saca {v["a_ciegas"]:.2f}')
    return out


# ====================================================================== el examen de un alumno
def examinar(leccion, alumno, dificultad=None, a_ciegas=True, otras=0, **escena):
    """Lo examina en todas las situaciones de la lección.  Con `otras`, en unas distintas de las de siempre.  `escena`: más opciones de `Escena`.

    Devuelve algo que espera a la nota «a ciegas», que se calcula en otro proceso mientras el alumno sigue con otra cosa."""
    sit, hechas, movimientos = [s + 1000 * otras for s in situaciones(leccion)], [], []
    for s in sit:
        if hasattr(alumno, 'empezar'):
            alumno.empezar()
        r, mov = _con_movimientos(leccion, alumno, s, dificultad, **escena)
        hechas.append(r)
        movimientos.append(mov)
    copias = _cruzar(leccion, dificultad, sit, movimientos) if a_ciegas else []

    def espera():
        r = dict(nota=media(hechas), notas=[h['nota'] for h in hechas])
        if copias:
            r['a_ciegas'] = media([p.result() for p in copias])
        claves = dict.fromkeys(k for h in hechas for k in h if k != 'nota')
        r['medidas'] = {k: round(float(np.mean([h[k] for h in hechas if k in h])), 4) for k in claves}
        return r
    return espera


def juzgar(r, v, aprobado, depende):
    """(¿aprueba?, por qué no).  `r` es lo que da `examinar`;  `v`, la vara de ese examen;  `depende`, si además tiene que hacerlo
    mirando dónde está cada cosa, y no de memoria."""
    if r['nota'] < aprobado:
        return False, f'saca {r["nota"]:.2f} y se aprueba con {aprobado:.2f}'
    no = []
    if min(r['notas']) < aprobado - MARGEN:
        no.append(f'una de las veces saca {min(r["notas"]):.2f}')
    if r['nota'] < v['nadie'] + MARGEN:
        no.append(f'un cuerpo que no hace nada saca {v["nadie"]:.2f}')
    if depende and r['nota'] < r.get('a_ciegas', 0.0) + MARGEN:
        no.append(f'repitiendo sus movimientos con las cosas en otro sitio saca {r["a_ciegas"]:.2f}: no mira lo que tiene delante')
    return not no, '; '.join(no)
