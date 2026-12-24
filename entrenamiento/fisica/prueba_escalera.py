# -*- coding: utf-8 -*-
"""
Prueba de la escalera y de la escuela, sin simulador ni cerebro: un alumno de mentira que aprende, se atasca y olvida.

    python -m entrenamiento.fisica.prueba_escalera
"""
import os
import shutil
import sys
import tempfile
import types

from ..alumno import escribir_json
from . import escalera as E
from . import escuela as S
from .alumnos import callar
from .escalera import DELANTE, Escalera, Objetivo, leer, paso
from .lecciones import LECCIONES
from .recetas import hay, leer as leer_receta


def ok(que, bien, detalle=''):
    print(f'  {"✔" if bien else "✘"} {que}{" · " + str(detalle) if detalle != "" else ""}')
    if not bien:
        raise SystemExit(1)


def vara_buena(examenes, medir=True):
    return [dict(nadie=0.0, maestro=1.0, experto=1.0, a_ciegas=0.0) for _ in examenes]


class DeMentira(S.Escuela):
    """Lo que sabe de cada lección sube con los minutos, hasta un techo.  Todo lo demás es la escuela de verdad."""

    def __init__(self, carpeta, techo=None, por_minuto=0.05, olvida=()):
        self.nombre, self.carpeta, self.dicho = 'mentira', carpeta, []
        self.reg = dict(alumno='mentira', semilla=1, control=False, minutos=0.0, episodios=0, etapas=[], desde={})
        self.ayuda, self.premio, self.repaso, self.avisa, self.suelta = 'a_demanda', 'ninguno', 0.25, self.dicho.append, True
        self.escalera, self.sabe, self.techo, self.por_minuto, self.olvida = Escalera(self.reg), {}, techo or {}, por_minuto, olvida
        os.makedirs(carpeta, exist_ok=True)

    def _episodio(self, o, segundos, repaso=False, sueltas=None):
        techo = self.techo.get(o.nombre, self.techo.get(o.leccion, 1.0) if not o.antes_de else 1.0)
        self.sabe[o.nombre] = min(techo, self.sabe.get(o.nombre, 0.0) + self.por_minuto * segundos / 60.0)
        self.reg['episodios'] += 1
        self.reg['minutos'] += segundos / 60.0
        return dict(objetivo=o.nombre, segundos=segundos, repaso=int(repaso), ayuda=0.5, fuerza_del_maestro=0.1, nota=self.sabe[o.nombre],
                    sueltas=self._sueltas(o) if sueltas is None else sueltas)

    def examen(self, etapa, objetivos, practica=None, otras=0):
        notas = {}
        for o in objetivos:
            nota = self.sabe.get(o.nombre, 0.0)
            if o.nombre in self.olvida and self.reg['minutos'] > self.olvida[o.nombre]:
                nota = 0.0
            notas[o.nombre] = dict(nota=nota, notas=[nota], a_ciegas=0.0, aprueba=nota >= o.aprobado, por_que_no='')
        self.reg['etapas'].append(dict(etapa=etapa, minutos=self.reg['minutos'], practica=practica, examen=notas))
        return notas

    def guardar(self):
        pass


def main():
    print('Los pasos de una dificultad')
    ok('sube hasta el tope y se acaba', [paso('cabeza', 'vaiven', x, +1) for x in (12.0, 20.0, 23.0, 24.0)] == [16.0, 24.0, 24.0, None])
    ok('baja hasta lo más fácil', [paso('cabeza', 'vaiven', x, -1) for x in (12.0, 5.0, 4.0)] == [8.0, 4.0, None])
    ok('un paso negativo sube bajando', [paso('de_pie', 'peso', x, s) for x, s in ((0.3, +1), (0.0, +1), (0.8, -1))] == [0.2, None, None])
    ok('sin límite, no se acaba', paso('agarrar', 'sostiene', 99.0, +1) == 102.0)
    ok('lo que se quita, se quita una vez', paso('tocar', 'sin_correa', False, +1) is True and paso('tocar', 'sin_correa', True, +1) is None)

    print('La escalera común')
    comunes = leer()
    ok('se lee, y cada objetivo tiene su lección', all(o.leccion in LECCIONES and o.titulo and o.ensena for o in comunes), len(comunes))
    ok('cada lección tiene su objetivo', set(LECCIONES) == {o.leccion for o in comunes}, sorted(set(LECCIONES) - {o.leccion for o in comunes}) or '')

    E.varas = vara_buena
    carpeta = tempfile.mkdtemp(prefix='escalera_')
    S_informe = types.ModuleType('informe')
    S_informe.informe = lambda nombre: None
    sys.modules[S.__package__ + '.informe'] = S_informe
    try:
        print('Un alumno que aprende')
        a = DeMentira(carpeta)
        siempre, pasos = [], 0
        while a.reg['minutos'] < 1500:
            a.subir(30.0)
            siempre.append(len(a.escalera.por_delante()))
            pasos += 1
        ok('siempre hay al menos tres por delante', min(siempre) >= DELANTE, f'el mínimo fue {min(siempre)}')
        orden = [n for n in a.reg['superados'] if n in {o.nombre for o in comunes}]
        ok('supera los comunes por orden', orden == [o.nombre for o in comunes] and list(a.reg['superados'].values()) == sorted(a.reg['superados'].values()))
        cabeza, tronco = (a.reg['superados'][n] + 0.01 for n in ('cabeza', 'tronco'))
        antes = [x for e in a.reg['etapas'] if e['practica'] and e['minutos'] <= cabeza for x in e['practica']['episodios']]
        luego = [x for e in a.reg['etapas'] if e['practica'] and e['minutos'] - e['practica']['minutos'] - e['practica']['repaso_min'] > tronco
                 for x in e['practica']['episodios']]
        ok('nadie le sujeta lo que ya sabe sostener', antes and luego and not any(x[3] for x in antes) and all(
            x[3] == {k: True for _, k, partes in S.SUELTAN if set(partes) & set(LECCIONES[a.escalera[x[0]].leccion].sujeta)} for x in luego),
           f'{sum(bool(x[3]) for x in luego)} de {len(luego)} ratos')
        ok('y la escalera sigue', len(a.reg['superados']) > len(comunes), f'{len(a.reg["superados"])} superados, {len(a.reg["propios"])} creados')
        veces = {}
        for x in a.reg['propios']:
            veces[x['leccion']] = veces.get(x['leccion'], 0) + 1
        ok('sin repetir ninguno', len({(o.leccion, str(sorted(o.dificultad.items()))) for o in a.escalera}) == len(a.escalera.todos))
        ok('y repartiendo entre todas las lecciones', len(veces) >= min(len(LECCIONES), len(a.reg['propios'])) - 1, veces)
        otra = Escalera(dict(a.reg))
        ok('al volver a abrirla, es la misma', [o.nombre for o in otra] == [o.nombre for o in a.escalera] and otra.toca().nombre == a.escalera.toca().nombre)

        print('Uno que se atasca')
        a = DeMentira(carpeta, techo=dict(cabeza=0.5))
        a.subir(600.0)
        apoyos = [o for o in a.escalera if o.antes_de]
        ok('le pone delante algo más fácil', bool(apoyos) and apoyos[0].antes_de == 'cabeza' and apoyos[0].dificultad['vaiven'] == 8.0, a.dicho[1][:90])
        ok('si no basta, lo aparca y sigue por otra rama', 'cabeza' in a.reg['aparcados'] and 'agarrar' in a.reg['superados'])
        ok('sin practicar lo que necesita el que no supera', not a.notas('mirar'))
        ok('y lo vuelve a intentar cuando sabe algo más', a.reg['aparcados']['cabeza'] > 0, a.reg['aparcados'])
        ok('el atasco no se lleva todo el tiempo', sum(e['practica']['minutos'] for e in a.reg['etapas'] if e['practica'] and
                                                         a.escalera[e['practica']['objetivo']].leccion == 'cabeza') < 0.7 * a.reg['minutos'])

        print('Uno que no puede con nada')
        a = DeMentira(carpeta, techo={n: 0.1 for n in LECCIONES})
        for o in list(a.escalera):
            a.techo[o.nombre] = 0.1
        a.techo = type('Bajo', (dict,), dict(get=lambda self, k, d=None: 0.1))()
        a.subir(5000.0)
        ok('se para y lo dice', any('atascado en todo' in x for x in a.dicho) and a.reg['minutos'] < 5000, a.dicho[-1][:80])

        print('Uno al que solo le tocan algunas lecciones')
        a = DeMentira(carpeta)
        a.subir(3000.0, lecciones=('cabeza', 'tronco'))
        ok('practica esas, y cuando las sabe lo dice', list(a.reg['superados'])[:2] == ['cabeza', 'tronco'] and 'no queda nada' in a.dicho[-1]
           and {a.escalera[n].leccion for n in a.reg['superados']} == {'cabeza', 'tronco'}, a.dicho[-1][:80])
        a.subir(60.0)
        ok('y luego puede seguir con las demás', a.reg['minutos'] < 3000 and any(a.escalera[n].leccion == 'mirar' for n in a.sabe))

        print('Uno que olvida')
        a = DeMentira(carpeta, olvida=dict(cabeza=60.0))
        a.subir(200.0)
        ok('lo que ya no aprueba deja de estar superado', any('olvidado cabeza' in x for x in a.dicho))
        ok('y vuelve a tocarle', any((e['practica'] or {}).get('objetivo') == 'cabeza' and e['minutos'] > 60 for e in a.reg['etapas']))

        print('Un control, y un rato de descanso')
        a = DeMentira(carpeta, techo=dict(agarrar=0.5), por_minuto=0.08)
        a.subir(150.0)
        a.descansar(8.0)
        ok('al descansar no practica nada, y luego se le examina de todo lo superado',
           a.reg['etapas'][-1]['practica']['objetivo'] == 'descanso' and set(a.reg['etapas'][-1]['examen']) == set(a.reg['superados']))
        os.makedirs(os.path.join(carpeta, 'otro'))
        escribir_json(os.path.join(carpeta, 'otro', 'fisica.json'), a.reg)
        S.ALUMNOS = carpeta
        b = DeMentira(carpeta, por_minuto=0.0)
        b.reg['etapas'] = a.reg['etapas'][:3]                       # lo cortaron: tiene que seguir donde estaba
        b.reg['minutos'] = a.reg['etapas'][2]['minutos']
        b.seguir_a('otro')

        def que_hizo(x):
            return [(e['etapa'], round(e['minutos'], 3), (e['practica'] or {}).get('episodios'), list(e['examen'])) for e in x.reg['etapas']]
        ok('el control hace lo mismo, episodio a episodio', que_hizo(b) == que_hizo(a), f'{len(b.reg["etapas"])} etapas')
        ok('y sin aprender, no supera nada', not b.reg['superados'] and not any(r['aprueba'] for e in b.reg['etapas'][3:] for r in e['examen'].values()))

        print('Lo que no nota quien tiene la correa callada')
        obs = dict(articulaciones={n: dict(angulo=0.1, carga=0.5) for n in ('tronco_I', 'tronco_D', 'hombro_D')}, cabeza_llevada=dict(giro=0.3, cabeceo=0.4, ladeo=0.2))
        callar(obs, ('tronco', 'tronco_lado', 'cuello', 'cuello_lado'))
        ok('lo que le sujetan', [obs['articulaciones'][n]['carga'] for n in ('tronco_I', 'tronco_D')] == [0.0, 0.0] and 'cabeceo' not in obs['cabeza_llevada'])
        ok('y solo eso', obs['articulaciones']['hombro_D'] == dict(angulo=0.1, carga=0.5) and obs['articulaciones']['tronco_I']['angulo'] == 0.1
           and obs['cabeza_llevada'] == dict(giro=0.3))

        print('Las recetas')
        for n in hay():
            r = leer_receta(n)
            ok(f'{n}: se lee, y sus opciones tienen valor', all(float(x.split('=')[1]) is not None for k in ('guia', 'memoria') for x in r[k].split(','))
               and set(r) <= {'guia', 'memoria', 'musculos', 'eta', 'correa_callada'}, f'{len(r["guia"].split(","))} del genoma')

        print('Lo que está mal escrito')
        ok('un objetivo que no existe se dice claro', _falla(lambda: a.escalera['nada'], KeyError))
        ok('y una dificultad que no existe, también', _falla(lambda: LECCIONES['cabeza'](None, None, volar=1), TypeError))
        ok('un objetivo se explica solo', Objetivo('x', 'tocar', dict(sin_correa=True, radio=0.05)).titulo == 'Alcanzar lo que le ofrecen (sin correa, radio 0,05)')
    finally:
        del sys.modules[S.__package__ + '.informe']
        shutil.rmtree(carpeta, ignore_errors=True)
    print('Todo bien')


def _falla(f, cual):
    try:
        f()
    except cual:
        return True
    return False


if __name__ == '__main__':
    main()
