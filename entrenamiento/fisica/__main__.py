# -*- coding: utf-8 -*-
"""
Las órdenes del entrenamiento en el simulador de física.  docs/ENTRENAMIENTO_FISICO.md las explica.

    python -m entrenamiento.fisica lecciones                    qué lecciones hay, y por dónde se hacen más difíciles
    python -m entrenamiento.fisica escalera [ALUMNO]            los objetivos, por orden, y por dónde va un alumno
    python -m entrenamiento.fisica comprobar [OBJETIVO…]        mide los exámenes sin cerebro, y dice si sirven
    python -m entrenamiento.fisica mostrar OBJETIVO [--quien …] para verlo en el panel del simulador
    python -m entrenamiento.fisica entrenar ALUMNO --minutos 60
    python -m entrenamiento.fisica examinar ALUMNO [OBJETIVO…]
    python -m entrenamiento.fisica descansar ALUMNO --minutos 20
    python -m entrenamiento.fisica informe ALUMNO

Un OBJETIVO es uno de la escalera, o el nombre de una lección tal como viene.
"""
import argparse
import os
import sys

from ..alumno import ALUMNOS, RAIZ, como_se_crio, num

PUERTO = 8765


def _ruta(alumno):
    return os.path.join(ALUMNOS, alumno, 'fisica.json')


def _ayuda(x):
    if x == 'a_demanda':
        return x
    if not 0.0 <= float(x) <= 1.0:
        raise argparse.ArgumentTypeError('a_demanda, o un número de 0 a 1')
    return float(x)


def _partes(argv):
    p = argparse.ArgumentParser(prog='python -m entrenamiento.fisica', description='Entrenamiento en el simulador de física.')
    sub = p.add_subparsers(dest='orden', required=True)
    sub.add_parser('lecciones', help='qué lecciones hay, y por dónde se hacen más difíciles')
    e = sub.add_parser('escalera', help='los objetivos, por orden')
    e.add_argument('alumno', nargs='?')
    c = sub.add_parser('comprobar', help='mide los exámenes sin cerebro, y dice si sirven')
    c.add_argument('objetivo', nargs='*')
    c.add_argument('--otra-vez', action='store_true', help='aunque ya estén medidos: hace falta si ha cambiado el simulador')
    m = sub.add_parser('mostrar', help='para verlo en el panel del simulador')
    m.add_argument('objetivo')
    m.add_argument('--quien', default='maestro', help='maestro (lleva el cuerpo), experto (lo hace con los músculos), nadie, o el nombre de un alumno')
    m.add_argument('--puerto', type=int, default=PUERTO)
    t = sub.add_parser('entrenar', help='sube la escalera: practica y se examina')
    t.add_argument('alumno')
    t.add_argument('--minutos', type=float, help='de práctica, contando los repasos')
    t.add_argument('--como', metavar='OTRO', help='hace lo mismo que ya hizo otro alumno, episodio a episodio (para un control)')
    t.add_argument('--etapa', type=float, default=10.0, help='minutos de práctica entre dos exámenes (%(default)g)')
    t.add_argument('--ayuda', type=_ayuda, default='a_demanda', help='a_demanda, o un número fijo de 0 a 1 (%(default)s)')
    t.add_argument('--premio', choices=('ninguno', 'logro', 'azar'), default='ninguno', help='una gota dulce cuando le sale (%(default)s)')
    t.add_argument('--repaso', type=float, default=0.25, help='minutos de repaso por cada uno del objetivo (%(default)g)')
    t.add_argument('--control', action='store_true', help='las microzonas del cerebelo no aprenden')
    t.add_argument('--escala', type=float, default=0.1)
    t.add_argument('--semilla', type=int, default=1)
    t.add_argument('--receta', help='de qué cerebro nace y con qué regla aprende: un archivo de recetas/')
    t.add_argument('--plantilla', help='carpeta del cerebro de partida, si no es el de esa escala y esa semilla')
    t.add_argument('--plasticidad', type=float, default=2.0)
    t.add_argument('--eta', type=float, help='cuánto cambian las microzonas')
    t.add_argument('--correa-callada', action='store_true', help='no nota lo que le sujeta lo que la lección no enseña (alumnos.Cerebro)')
    t.add_argument('--sujetar-siempre', action='store_true', help='le sujeta también lo que ya sabe sostener solo: así se le olvida (para comparar)')
    t.add_argument('--lecciones', type=lambda x: tuple(x.split(',')), default=(), help='solo los objetivos de esas lecciones, separadas por comas')
    x = sub.add_parser('examinar', help='lo examina, sin que aprenda')
    x.add_argument('alumno')
    x.add_argument('objetivo', nargs='*', help='por omisión, los que ya superó y el que le toca')
    d = sub.add_parser('descansar', help='noches y días sin maestro, y el examen de lo que sabía')
    d.add_argument('alumno')
    d.add_argument('--minutos', type=float, default=20.0)
    i = sub.add_parser('informe', help='rehace informe.md e informe.png')
    i.add_argument('alumno')
    i.add_argument('--salida')
    for s in (t, x, d):
        s.add_argument('--en-vivo', action='store_true', help='se puede mirar desde el panel del simulador mientras dura')
    for s in (m, t, x, d):
        s.add_argument('--dispositivo', type=str.lower, choices=('cpu', 'gpu'))
        s.add_argument('--hilos', type=int)
    a = p.parse_args(argv)
    if a.orden == 'entrenar' and (a.minutos is None) == (a.como is None):
        p.error('hay que decir --minutos, o --como OTRO')
    return a


def _busca(nombre, escalera):
    """Un objetivo de la escalera, o una lección tal como viene."""
    from .escalera import Objetivo
    from .lecciones import LECCIONES
    for o in escalera:
        if o.nombre == nombre:
            return o
    if nombre in LECCIONES:
        return Objetivo(nombre, nombre)
    raise SystemExit(f'no hay ningún objetivo ni lección «{nombre}».  Hay: {", ".join(dict.fromkeys([o.nombre for o in escalera] + list(LECCIONES)))}')


# ====================================================================== mirar
def lecciones():
    from .lecciones import LECCIONES
    for L in LECCIONES.values():
        dura = f'{L.intentos} intentos' if L.intentos else f'{L.segundos:g} s'
        print(f'\n{L.nombre}: {L.titulo}\n    {" ".join((L.__doc__ or "").split())}\n    escena {L.escena} · examen: {L.situaciones} de {dura} · se aprueba con {num(L.aprobado)}')
        for k, como in L.crece.items():
            if isinstance(como, list):
                print(f'    {k}: {" → ".join(map(_dice, como))}')
            else:
                print(f'    {k}: {_dice(getattr(L, k))} (la más fácil, {_dice(como[2])}; la más difícil, {_dice(como[1])}; de {_dice(abs(como[0]))} en {_dice(abs(como[0]))})')


def _dice(x):
    return 'sin límite' if x is None else 'sí' if x is True else 'no' if x is False else f'{x:g}'.replace('.', ',')


def escalera(alumno):
    from .escalera import DELANTE, Escalera
    from .examen import varas
    reg = como_se_crio(_ruta(alumno)) if alumno else {}
    if reg is None:
        raise SystemExit(f'no hay ningún alumno «{alumno}» en esta escuela')
    esc = Escalera(reg)
    ahora = esc.toca()
    for i, (o, v) in enumerate(zip(esc, varas([o.examen for o in esc], medir=False)), 1):
        marca = '✔' if o.nombre in reg['superados'] else '▶' if o is ahora else '‖' if esc.aparcado(o) else ' '
        techo = f'experto {num(v["experto"])}' if v else 'sin medir'
        print(f'{marca} {i:>3}  {o.nombre:<18} {o.titulo:<44} aprueba con {num(o.aprobado)} · {techo}' + (f' · necesita {", ".join(o.necesita)}' if o.necesita else ''))
    print(f'\n▶ toca: {ahora.nombre if ahora else "ninguno: está atascado en todos"}.  Detrás: {", ".join(o.nombre for o in esc.por_delante()[:DELANTE])}')


def comprobar(cuales, otra_vez):
    from .escalera import leer
    from .examen import problemas, varas
    comunes = leer()
    pedidos = [_busca(n, comunes) for n in cuales] or comunes
    print(f'{"objetivo":<18} {"nadie":>6} {"maestro":>8} {"experto":>8} {"de memoria":>11}', flush=True)

    def fila(leccion, dificultad, v):
        for o in pedidos:
            if o.examen == (leccion, dificultad):
                pegas = problemas(v, o.aprobado, o.depende)
                print(f'{o.nombre:<18} ' + ' '.join(f'{num(v.get(q)):>{n}}' for q, n in (('nadie', 6), ('maestro', 8), ('experto', 8), ('a_ciegas', 11)))
                      + '   ' + ('; '.join(pegas) or 'sirve'), flush=True)
    medidas = varas([o.examen for o in pedidos], otra_vez=otra_vez, al_llegar=fila)
    mal = [o.nombre for o, v in zip(pedidos, medidas) if problemas(v, o.aprobado, o.depende)]
    print(f'no sirven {len(mal)} de {len(pedidos)}: {", ".join(mal)}' if mal else f'sirven todos ({len(pedidos)})')
    return 1 if mal else 0


def mostrar(objetivo, quien, puerto, dispositivo, hilos):
    """Espera a que el panel inicie el experimento, y da la lección una y otra vez."""
    if quien not in ('maestro', 'experto', 'nadie') and como_se_crio(_ruta(quien)) is None:
        raise SystemExit(f'no hay ningún alumno «{quien}» en esta escuela')
    from .alumnos import Relajado
    from .escalera import Escalera, leer
    from .escena import Escena
    from .examen import preparar
    from .experto import Experto
    from .leccion import Clase
    if quien not in ('maestro', 'experto', 'nadie'):
        from .escuela import Escuela
        s = Escuela(quien, dispositivo=dispositivo, hilos=hilos)
        o, alumno = _busca(objetivo, Escalera(s.reg)), s.alumno
        alumno.c.aprendizaje = alumno.c.estructural = False
    else:
        o, alumno = _busca(objetivo, leer()), None
    vez = 1
    print(f'{o.titulo}.  En el panel del simulador, inicia el experimento «maestro-{preparar(*_examen(o)).escena}».  Ctrl+C para terminar.', flush=True)
    while True:
        le = preparar(*_examen(o, vez))
        if quien in ('maestro', 'nadie'):
            alumno = Relajado()
        elif quien == 'experto':
            alumno = Experto(le.c)
        else:
            alumno.empezar()
        with Escena(le.escena, puerto, lanzar=False) as escena:
            r = Clase(escena, le.c, le, alumno, 1.0 if quien == 'maestro' else 0.0).vivir()
        print(f'{vez}: ' + ', '.join(f'{k.replace("_", " ")} {num(v)}' for k, v in r.items()), flush=True)
        vez += 1


def _examen(o, semilla=1):
    return o.leccion, semilla, o.dificultad


# ====================================================================== un alumno
def _nace(a):
    """De dónde sale un alumno nuevo: del mismo cerebro que otro, si va a hacer lo mismo que él, o de una receta."""
    if a.como:
        otro = como_se_crio(_ruta(a.como))
        if otro is None:
            raise SystemExit(f'no hay ningún alumno «{a.como}» en esta escuela')
        a.plantilla, a.eta, a.correa_callada = os.path.join(RAIZ, otro['plantilla']), otro.get('eta'), otro.get('correa_callada', False)
    elif a.receta:
        from .recetas import leer, poner, recien_nacido
        r = leer(a.receta)
        poner(r)
        a.plantilla = a.plantilla or recien_nacido(a.receta, a.escala, a.semilla, a.dispositivo, a.hilos)
        a.eta, a.correa_callada = r.get('eta') if a.eta is None else a.eta, a.correa_callada or r.get('correa_callada', False)


def main(argv=None):
    for f in (sys.stdout, sys.stderr):
        try:
            f.reconfigure(encoding='utf-8')
        except Exception:
            pass
    a = _partes(argv)
    if a.orden == 'lecciones':
        return lecciones()
    if a.orden == 'escalera':
        return escalera(a.alumno)
    if a.orden == 'comprobar':
        return comprobar(a.objetivo, a.otra_vez)
    if a.orden == 'mostrar':
        try:
            return mostrar(a.objetivo, a.quien, a.puerto, a.dispositivo, a.hilos)
        except KeyboardInterrupt:
            return 0
    suyo = como_se_crio(_ruta(a.alumno))               # su genoma y sus músculos, antes de importar nada del cerebro
    if a.orden == 'entrenar' and suyo is None:
        _nace(a)
    from .informe import informe
    if a.orden == 'informe':
        print(informe(a.alumno, a.salida))
        return 0
    if a.orden != 'entrenar' and not os.path.exists(_ruta(a.alumno)):
        raise SystemExit(f'no hay ningún alumno «{a.alumno}» en esta escuela')
    from .escuela import Escuela
    opciones = dict(dispositivo=a.dispositivo, hilos=a.hilos, en_vivo=a.en_vivo)
    if a.orden == 'entrenar':
        s = Escuela(a.alumno, a.ayuda, a.premio, a.repaso, plantilla=a.plantilla, escala=a.escala, semilla=a.semilla, plasticidad=a.plasticidad,
                    control=a.control, eta=a.eta, correa_callada=a.correa_callada, suelta=not a.sujetar_siempre, **opciones)
        if a.como:
            s.seguir_a(a.como)
        else:
            s.subir(a.minutos, a.etapa, a.lecciones)
    else:
        s = Escuela(a.alumno, **opciones)
        if a.orden == 'descansar':
            s.descansar(a.minutos)
        else:
            toca = s.escalera.toca()
            nombres = a.objetivo or list(s.reg['superados']) + ([toca.nombre] if toca else [])
            s.examen('examen', [_busca(n, s.escalera) for n in nombres])
    print(informe(a.alumno))
    return 0


if __name__ == '__main__':
    sys.exit(main())
