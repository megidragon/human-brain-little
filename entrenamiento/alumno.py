# -*- coding: utf-8 -*-
"""
La carpeta de un alumno: su cerebro, cómo se crió y el registro de lo que aprende.

    entrenamiento/alumnos/NOMBRE/
        cerebro/                 el estado del cerebro, que se puede cargar en cualquier mundo;
        ARCHIVO.json             lo que lleva hecho: cada escuela apunta lo suyo;
        pesos.npz, pesos.jsonl   cómo han cambiado sus sinapsis (cerebro/registro.py).

El genoma, la memoria y los músculos se eligen con variables de entorno y el cerebro los lee al importarse.  Se apuntan
con el alumno, y `como_se_crio` los vuelve a poner: hay que llamarla antes de importar nada de `cerebro`.
"""
import contextlib
import json
import os
import sys
import time

import numpy as np

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ALUMNOS = os.path.join(RAIZ, 'entrenamiento', 'alumnos')
CRIANZA = dict(guia='CEREBRO_GUIA', memoria='CEREBRO_MEMORIA', musculos='CEREBRO_CUERPO')
TASAS = {'M1': 'ctx.m1.*.L5_ET', 'oliva': 'bul.oliva.*.zonas', 'Purkinje': 'cbl.zonas.*.purkinje', 'núcleo': 'cbl.zonas.*.nucleo',
         'rojo': 'mes.rojo.*.zonas', 'motoneuronas': 'sal.medular.*.motoneuronas'}


def como_se_crio(ruta):
    """Lo apuntado de un alumno (None si es nuevo), con su genoma, su memoria y sus músculos ya puestos."""
    if not os.path.exists(ruta):
        return None
    with open(ruta, encoding='utf-8') as f:
        reg = json.load(f)
    for k, variable in CRIANZA.items():
        suya, mia = reg.get(k, ''), os.environ.get(variable, '')
        if mia == suya:
            continue
        if mia:
            raise SystemExit(f'el alumno se crió con otro valor de {variable}, el de {ruta}: quita la variable')
        if 'cerebro' in sys.modules:
            raise RuntimeError(f'{variable} es la del alumno, y hay que ponerla antes de importar el cerebro: llama antes a como_se_crio')
        os.environ[variable] = suya
    return reg


def escribir_json(ruta, que):
    """De una vez: si se corta a medias, queda el de antes."""
    with open(ruta + '.tmp', 'w', encoding='utf-8') as f:
        json.dump(que, f, ensure_ascii=False, indent=1)
    os.replace(ruta + '.tmp', ruta)


class Alumno:
    """Un cerebro con su cuerpo, cargado de su carpeta o, si es nuevo, de la plantilla.

    nuevo         lo que apunta su escuela al crearlo
    plantilla     carpeta del cerebro de partida (por omisión, el adulto de esa escala y esa semilla)
    plasticidad   cuánto cambian las sinapsis (2, como los bots de Minecraft);  eta  lo mismo, solo en las microzonas del cerebelo
    control       las fibras paralelas de las microzonas no aprenden: lo que mejore así no es aprendizaje de la lección"""
    ARCHIVO = 'alumno.json'
    DT_MS = 50

    def __init__(self, nombre, nuevo, plantilla=None, escala=0.1, semilla=1, dispositivo=None, plasticidad=2.0, control=False,
                 hilos=None, eta=None):
        self.nombre, self.carpeta = nombre, os.path.join(ALUMNOS, nombre)
        self.ruta, self.estado = os.path.join(self.carpeta, self.ARCHIVO), os.path.join(self.carpeta, 'cerebro')
        self.reg = como_se_crio(self.ruta)
        from cerebro.interfaz import Cuerpo
        from cerebro.interfaz.__main__ import carpeta_adulto, cerebro_adulto
        from cerebro.registro import RegistroPesos
        sigue = self.reg is not None and os.path.exists(os.path.join(self.estado, 'cerebro.json'))
        if not sigue and os.path.exists(self.estado):
            raise SystemExit(f'{self.estado} ya tiene un cerebro que no es de esta escuela: usa otro nombre')
        origen = self.estado if sigue else (plantilla or carpeta_adulto(escala, semilla))
        self.c = c = cerebro_adulto(carpeta=origen, hilos=hilos, dispositivo=dispositivo)
        self.cu = Cuerpo(c, dt_ms=self.DT_MS, fisiologia=True, compresion=72.0, deglucion='refleja', detalle='minimo')
        if sigue:
            self.cu.cargar(self.estado, cerebro=False)
        else:
            self.reg = dict(alumno=nombre, plantilla=os.path.relpath(origen, RAIZ).replace('\\', '/'),
                            **{k: os.environ.get(v, '') for k, v in CRIANZA.items()}, escala=c.red.escala, semilla=c.red.semilla,
                            control=bool(control), eta=eta, creado=time.strftime('%Y-%m-%d %H:%M'), minutos=0.0, episodios=0, etapas=[],
                            **nuevo)
        c.q.plast = float(plasticidad)
        if self.reg['control'] or self.reg.get('eta'):
            for q, pr in enumerate(c.red.proys):
                if pr.regla.startswith('cerebelo') and ('.zonas.' in pr.destino or '.cabeza.' in pr.destino):
                    c.red.pr_eta0[q] = 0.0 if self.reg['control'] else float(self.reg['eta'])
                    if self.reg['control']:
                        c.red.pr_eta[q] = 0.0
        self.pesos = RegistroPesos(c, os.path.join(self.carpeta, 'pesos'))
        self.nueva = not sigue

    @contextlib.contextmanager
    def tasas(self):
        """with alumno.tasas() as hz: …   Al salir, `hz` tiene los disparos por segundo de cada población del camino motor."""
        c, r, hz = self.c, self.c.red, {}
        c.al_dia('cuenta')
        antes, t = r.cuenta.copy(), c.t
        yield hz
        c.al_dia('cuenta')
        for k, patron in TASAS.items():
            quienes = c.ids(patron)
            if len(quienes) and c.t > t:
                ids = np.concatenate([np.arange(*r.rango(r.nombres[i])) for i in quienes])
                hz[k] = round(float((r.cuenta[ids] - antes[ids]).mean() / ((c.t - t) * 1e-3)), 2)

    def mirar_pesos(self, etapa):
        """Apunta cómo están las sinapsis.  Devuelve cuánto han cambiado las microzonas desde el principio (None si no tiene)."""
        w = self.pesos.mirar(etapa=etapa, minutos=round(self.reg['minutos'], 2))
        if not w.get('musculos'):
            return None
        cambio = round(float(np.mean([x['cambio'] for x in w['musculos'].values()])), 4)
        if self.reg['control'] and cambio > 0:
            raise SystemExit('esto no es un control: las fibras paralelas de las microzonas han cambiado')
        return cambio

    def guardar(self):
        os.makedirs(self.carpeta, exist_ok=True)
        self.cu.guardar(self.estado)
        escribir_json(self.ruta, self.reg)


# ====================================================================== lo que se cuenta de sus pesos
def num(x, d=2):
    return '—' if x is None else f'{x:.{d}f}'.replace('.', ',')


def tablas_de_pesos(pesos):
    """Las de un informe en Markdown: los músculos y las vías que más han cambiado, mirada a mirada."""
    from cerebro.registro import que_aprenden
    ult, L = pesos[-1], []
    cabecera = [' | ' + ' | '.join(p['etapa'] for p in pesos) + ' |', '|' + '---|' * (len(pesos) + 1)]
    if ult.get('musculos'):
        L += ['', '## Los músculos que más han cambiado', '',
              'Peso medio de las fibras paralelas de su microzona, en proporción al máximo. Si baja, las células de Purkinje frenan menos y el músculo tira más.', '',
              '| Músculo' + cabecera[0], cabecera[1]]
        for k in sorted(ult['musculos'], key=lambda k: -ult['musculos'][k]['cambio'])[:14]:
            L.append(f'| {k} | ' + ' | '.join(num(p['musculos'][k]['peso']) for p in pesos) + ' |')
    for aprenden, titulo, texto, n in (
            (True, 'Las vías que más han aprendido', 'Cuánto se ha apartado cada sinapsis de su peso de partida, en proporción al máximo '
             '(raíz de la media de los cuadrados).', 14),
            (False, 'Las vías inhibidoras que más se han reajustado', 'Su regla solo acomoda el freno de cada neurona a su actividad: aquí no hay nada '
             'aprendido, pero dice qué partes del cerebro trabajan de otra manera.', 5)):
        L += ['', f'## {titulo}', '', texto, '', '| Vía' + cabecera[0], cabecera[1]]
        for k in sorted(que_aprenden(ult, aprenden), key=lambda k: -ult['vias'][k]['cambio'])[:n]:
            L.append(f'| `{k}` | ' + ' | '.join(num(p['vias'].get(k, {}).get('cambio'), 3) for p in pesos) + ' |')
    return L
