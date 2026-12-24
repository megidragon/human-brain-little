# -*- coding: utf-8 -*-
"""
La escalera de objetivos: qué toca aprender ahora y qué viene después.  No se acaba nunca.

Un objetivo es una lección, con una dificultad y una nota con la que se aprueba.  Los pensados a mano están en
`escalera.toml`, por orden.  **Siempre tiene que haber al menos tres por delante del que se practica**: al aprobar uno y pasar
al siguiente, `mantener` crea los que falten.

De dónde sale un objetivo nuevo:

    a mano       una tarea distinta, o dos cosas sabidas a la vez.  Es lo que de verdad añade algo, y cómo pensarla está en
                 docs/ENTRENAMIENTO_FISICO.md
    un escalón   lo mismo, más difícil: la lección que menos veces se ha subido, un paso más en lo que diga su `crece`.  Lo crea
                 el programa, para que la escalera siga aunque nadie piense objetivos
    un apoyo     lo mismo, más fácil, cuando el alumno se atasca.  Se pone delante del que se le resiste

Los escalones y los apoyos son de cada alumno, y se apuntan con él.  Ninguno entra sin haber medido su examen sin cerebro
(`examen.vara`): si un experto con los mismos músculos no lo aprueba, o si lo aprueba un cuerpo inerte, no sirve.
"""
import collections
import functools
import os
import tomllib
from dataclasses import asdict, dataclass, field

from .examen import problemas, varas
from .lecciones import LECCIONES

RUTA = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'escalera.toml')
DELANTE = 3


@dataclass
class Objetivo:
    nombre: str
    leccion: str
    dificultad: dict = field(default_factory=dict)     # lo que cambia respecto a la lección tal como viene
    titulo: str = ''
    ensena: str = ''                                   # qué añade a lo que ya se sabía
    necesita: list = field(default_factory=list)       # los objetivos que hay que haber superado antes
    aprobado: float = 0.0                              # la nota con la que se aprueba (por omisión, la de la lección)
    depende: bool | None = None                        # si además no vale hacerlo de memoria (por omisión, lo que diga la lección)
    de: str = ''                                       # el objetivo del que salió, si lo creó el programa
    antes_de: str = ''                                 # y, si es un apoyo, delante de cuál va

    def __post_init__(self):
        L = LECCIONES[self.leccion]
        self.aprobado = self.aprobado or L.aprobado
        self.depende = L.depende if self.depende is None else self.depende
        self.titulo = self.titulo or L.titulo + (f' ({en_palabras(self.dificultad)})' if self.dificultad else '')

    @property
    def examen(self):
        return self.leccion, self.dificultad


def en_palabras(dificultad):
    return ', '.join(k.replace('_', ' ') if v is True else f'{k.replace("_", " ")} {v:g}'.replace('.', ',')
                     for k, v in dificultad.items() if v is not False)


def paso(leccion, clave, valor, sentido):
    """El valor que sigue de una dificultad, más difícil (+1) o más fácil (−1).  None, si no hay más."""
    como = LECCIONES[leccion].crece[clave]
    if isinstance(como, list):
        i = como.index(valor) + sentido
        return como[i] if 0 <= i < len(como) else None
    cuanto, dificil, facil = como
    limite, nuevo = dificil if sentido > 0 else facil, round(valor + sentido * cuanto, 6)
    if limite is None or (limite - nuevo) * sentido * cuanto >= 0:
        return nuevo
    return limite if abs(limite - valor) > 1e-6 else None


@functools.lru_cache(maxsize=None)
def _texto(ruta):
    """Se lee una sola vez: un entrenamiento dura horas, y sigue con la escalera con la que empezó aunque entretanto alguien la cambie."""
    with open(ruta, encoding='utf-8') as f:
        return f.read()


def leer(ruta=RUTA):
    """Los objetivos pensados a mano, comprobados: que no se repitan, que existan sus lecciones, y que lo que necesitan vaya antes."""
    todos = [Objetivo(**x) for x in tomllib.loads(_texto(ruta))['objetivo']]
    vistos = set()
    for o in todos:
        if o.nombre in vistos:
            raise ValueError(f'{ruta}: hay dos objetivos «{o.nombre}»')
        if falta := set(o.necesita) - vistos:
            raise ValueError(f'{ruta}: «{o.nombre}» necesita {", ".join(falta)}, que no está antes')
        if raras := set(o.dificultad) - set(LECCIONES[o.leccion].crece):
            raise ValueError(f'{ruta}: la lección «{o.leccion}» no tiene la dificultad {", ".join(raras)}')
        vistos.add(o.nombre)
    return todos


class Escalera:
    """La de un alumno: la común, más sus escalones y sus apoyos.

    reg   lo apuntado del alumno: `superados` {nombre: en qué minuto}, `aparcados` {nombre: cuántos tenía superados entonces} y `propios`"""

    def __init__(self, reg):
        self.reg, self.lecciones = reg, ()             # lecciones: si se dan, solo tocan los objetivos de esas
        for k, v in (('superados', {}), ('aparcados', {}), ('propios', [])):
            reg.setdefault(k, v)
        self.todos = leer()
        for x in reg['propios']:
            self._meter(Objetivo(**x))

    def _meter(self, o):
        nombres = [x.nombre for x in self.todos]
        self.todos.insert(nombres.index(o.antes_de) if o.antes_de in nombres else len(nombres), o)

    def _crear(self, o):
        self.reg['propios'].append(asdict(o))
        self._meter(o)
        return o

    def __iter__(self):
        return iter(self.todos)

    def __getitem__(self, nombre):
        for o in self.todos:
            if o.nombre == nombre:
                return o
        raise KeyError(f'no hay ningún objetivo «{nombre}» (hay: {", ".join(x.nombre for x in self.todos)})')

    # ------------------------------------------------------------------ dónde está el alumno
    def quedan(self):
        return [o for o in self.todos if o.nombre not in self.reg['superados']]

    def aparcado(self, o):
        """Se atascó en él, y todavía no ha superado ningún otro: lo nuevo que sepa puede ayudarle."""
        return len(self.reg['superados']) <= self.reg['aparcados'].get(o.nombre, -1)

    def toca(self):
        """El que hay que practicar: el primero sin superar del que ya se sabe lo que necesita.  None, si está atascado en todos."""
        for o in self.quedan():
            if self.lecciones and o.leccion not in self.lecciones:
                continue
            if set(o.necesita) <= set(self.reg['superados']) and not self.aparcado(o):
                return o
        return None

    def por_delante(self):
        """Los que vienen detrás del que toca, por orden.  Los aparcados no cuentan: por ahí ahora no puede seguir."""
        ahora = self.toca()
        return [o for o in self.quedan() if o is not ahora and not self.aparcado(o)]

    # ------------------------------------------------------------------ los que crea el programa
    def _escalones(self):
        """Los candidatos a escalón, por orden: primero la lección que menos veces se ha subido, en lo que menos se le ha subido."""
        ultimo = {o.leccion: o for o in self.todos if not o.antes_de}
        veces = collections.Counter(o.leccion for o in self.todos if o.de and not o.antes_de)
        for leccion in sorted(ultimo, key=lambda n: veces[n]):              # a igualdad, por el orden de la escalera
            o, L = ultimo[leccion], LECCIONES[leccion]
            if self.aparcado(o):
                continue
            de_esta = [x for x in self.todos if x.leccion == leccion and not x.antes_de]
            for k in sorted(L.crece, key=lambda k: len({x.dificultad.get(k, getattr(L, k)) for x in de_esta})):
                v = paso(leccion, k, o.dificultad.get(k, getattr(L, k)), +1)
                if v is not None:
                    yield Objetivo(f'{leccion}-{len(de_esta) + 1}', leccion, {**o.dificultad, k: v}, necesita=[o.nombre],
                                   ensena=f'Lo mismo que «{o.nombre}», más difícil: {en_palabras({k: v})}.', aprobado=o.aprobado,
                                   depende=o.depende, de=o.nombre)

    def mantener(self, avisa=print):
        """Crea los escalones que falten para que haya DELANTE objetivos por delante.  Devuelve los nuevos."""
        nuevos, no_sirven = [], set()
        while len(self.por_delante()) < DELANTE:
            for o in self._escalones():
                clave = (o.leccion, str(sorted(o.dificultad.items())))
                if clave in no_sirven:
                    continue
                pegas = problemas(varas([o.examen])[0], o.aprobado, o.depende)
                if not pegas:
                    nuevos.append(self._crear(o))
                    avisa(f'objetivo nuevo: {o.nombre}, «{o.titulo}»')
                    break
                no_sirven.add(clave)
                avisa(f'{o.leccion} con {en_palabras(o.dificultad)} no sirve de objetivo: {"; ".join(pegas)}')
            else:
                avisa('no se puede hacer más difícil ninguna lección de las que sabe: hay que pensar un objetivo nuevo '
                      '(docs/ENTRENAMIENTO_FISICO.md) y añadirlo a escalera.toml')
                break
        return nuevos

    def apoyo(self, o):
        """Pone delante de un objetivo otro igual y más fácil, y lo devuelve.  None, si ya no se puede hacer más fácil."""
        L, facil = LECCIONES[o.leccion], dict(o.dificultad)
        for k, como in L.crece.items():
            if not isinstance(como, list):              # quitar un apoyo que ya se había quitado sería volver al objetivo anterior
                v = paso(o.leccion, k, o.dificultad.get(k, getattr(L, k)), -1)
                if v is not None:
                    facil[k] = v
        if any(x.leccion == o.leccion and x.dificultad == facil for x in self.todos):
            return None                                 # ya no hay nada más fácil, o ya lo probó
        n = sum(1 for x in self.todos if x.antes_de and x.nombre.startswith(f'{o.nombre}-apoyo')) + 1
        nuevo = Objetivo(f'{o.nombre}-apoyo-{n}', o.leccion, facil, necesita=list(o.necesita), aprobado=o.aprobado, depende=False, de=o.nombre,
                         antes_de=o.nombre, ensena=f'«{o.nombre}» se le resiste: lo mismo, más fácil, y vale hacerlo de memoria.')
        return None if problemas(varas([nuevo.examen])[0], nuevo.aprobado, nuevo.depende) else self._crear(nuevo)
