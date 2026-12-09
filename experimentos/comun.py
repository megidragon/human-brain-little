# -*- coding: utf-8 -*-
"""Utilidades comunes de los experimentos."""
import json
import os
import sys
import time

import numpy as np

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if RAIZ not in sys.path:
    sys.path.insert(0, RAIZ)
try:
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

from cerebro import Cerebro  # noqa: E402

RESULTADOS = os.path.join(RAIZ, 'resultados')


def carpeta_estado(escala):
    return os.path.join(RESULTADOS, f'estado_adulto_{escala:g}')


def preparar(escala, segundos=30.0, semilla=1, rehacer=False, verbose=True):
    """Devuelve un cerebro adulto a la escala pedida.  Si ya hay un estado
    guardado lo carga; si no, lo desarrolla desde cero y lo guarda."""
    carpeta = carpeta_estado(escala)
    c = Cerebro(escala=escala, semilla=semilla, verbose=verbose)
    if os.path.exists(os.path.join(carpeta, 'cerebro.json')) and not rehacer:
        try:
            c.cargar(carpeta)
            if verbose:
                print(f'Estado adulto cargado de {carpeta} (t = {c.t / 1000:.0f} s)', flush=True)
            return c
        except ValueError as e:
            print(f'No se puede reutilizar {carpeta}: {e}. Se desarrolla de nuevo.', flush=True)
            c = Cerebro(escala=escala, semilla=semilla, verbose=verbose)
    c.desarrollar(segundos)
    c.madurar()
    c.guardar(carpeta)
    if verbose:
        print(f'Estado adulto guardado en {carpeta}', flush=True)
    return c


class Banco:
    """Repone el mismo cerebro adulto antes de cada condición experimental, de
    modo que todas las condiciones parten del mismo instante y solo difieren
    en la intervención."""

    def __init__(self, escala, aprendizaje=False, verbose=True):
        self.escala = escala
        self.aprendizaje = aprendizaje
        self.c = preparar(escala, verbose=verbose)
        self.semilla = self.c.red.semilla

    def reponer(self, placebo=0, aprendizaje=None):
        """placebo > 0: mismo cerebro, otra realización del ruido de fondo."""
        c = self.c
        c.red.semilla = self.semilla
        c.retirar_farmacos()
        c.q.extra[...] = 0.0
        c.red.pp_iext[:] = 0.0
        c.cargar(carpeta_estado(self.escala))
        ap = self.aprendizaje if aprendizaje is None else aprendizaje
        c.congelar(estructura=True, aprendizaje=not ap, homeostasis=True)
        c.reposo()
        c.red.semilla = self.semilla + 7919 * placebo
        return c


def ensayos(c, encender, apagar, lecturas, n=6, ms_on=600, ms_off=900, ms_inicio=100, ms_fin=400,
            quimica=None):
    """Repite n veces: medir línea base -> encender -> medir -> apagar.

    lecturas: {etiqueta: patrón} o {etiqueta: (patrón, grupo)}          -> tasas en Hz
    quimica:  {etiqueta: (sustancia, región)} (región None = todo)      -> nivel relativo al tónico
    Devuelve {etiqueta: (base, respuesta, t de Student del cambio pareado)}."""
    quimica = quimica or {}
    B = {k: [] for k in list(lecturas) + list(quimica)}
    R = {k: [] for k in B}
    for _ in range(n):
        b = c.medir(ms_off)
        encender()
        c.avanzar(ms_inicio)
        m = c.medir(ms_on)
        apagar()
        c.avanzar(ms_fin)
        for k, p in lecturas.items():
            pat, g = (p, None) if isinstance(p, str) else p
            B[k].append(b.tasa(pat, g))
            R[k].append(m.tasa(pat, g))
        for k, (sus, reg) in quimica.items():
            B[k].append(b.nivel(sus, reg))
            R[k].append(m.nivel(sus, reg))
    out = {}
    for k in B:
        b, r = np.array(B[k]), np.array(R[k])
        d = r - b
        ee = d.std(ddof=1) / np.sqrt(n) if n > 1 else float('nan')
        t = float(d.mean() / ee) if ee > 0 else (0.0 if abs(d.mean()) < 1e-12 else float('inf') * np.sign(d.mean()))
        out[k] = (float(b.mean()), float(r.mean()), t)
    return out


def veredicto(esperado, base, resp, t, t_min=2.5):
    """Compara un cambio medido con la predicción anatómica.
    esperado: '+' sube, '-' baja, '0' no cambia (control), '?' sin predicción.
    Devuelve 'si', 'debil' (dirección correcta sin significación), 'no' o ''."""
    if esperado == '?':
        return ''
    rel = (resp - base) / max(abs(base), 0.05)
    if esperado == '0':
        return 'si' if (abs(rel) < 0.15 or abs(t) < t_min) else 'no'
    s = 1.0 if esperado == '+' else -1.0
    if s * rel >= 0.05 and s * t >= t_min:
        return 'si'
    if s * rel > 0 and s * t > 0:
        return 'debil'
    return 'no'


def tabla(titulo, res, nota='', esperado=None, unidad='Hz'):
    """Tabla Markdown de un conjunto de ensayos (con la predicción, si se da)."""
    marca = {'si': '✔', 'debil': '≈', 'no': '✘', '': ''}
    flecha = {'+': '↑', '-': '↓', '0': '=', '?': ''}
    lin = [f'### {titulo}', '']
    if nota:
        lin += [nota, '']
    if esperado:
        lin += [f'| Lectura | Base ({unidad}) | Estímulo ({unidad}) | Cambio | t | Predicho | ¿Se cumple? |',
                '|---|---:|---:|---:|---:|:---:|:---:|']
    else:
        lin += [f'| Lectura | Base ({unidad}) | Estímulo ({unidad}) | Cambio | t |', '|---|---:|---:|---:|---:|']
    for k, (b, r, t) in res.items():
        fila = f'| {k} | {b:.2f} | {r:.2f} | ×{r / max(b, 0.05):.2f} | {t:+.1f} |'
        if esperado:
            e = esperado.get(k, '?')
            fila += f' {flecha[e]} | {marca[veredicto(e, b, r, t)]} |'
        lin.append(fila)
    return chr(10).join(lin) + chr(10)


def escribir(nombre, texto):
    os.makedirs(RESULTADOS, exist_ok=True)
    ruta = os.path.join(RESULTADOS, nombre)
    with open(ruta, 'w', encoding='utf-8', newline='\n') as f:
        f.write(texto)
    return ruta


def guardar_json(nombre, datos):
    os.makedirs(RESULTADOS, exist_ok=True)
    ruta = os.path.join(RESULTADOS, nombre)
    with open(ruta, 'w', encoding='utf-8') as f:
        json.dump(datos, f, ensure_ascii=False, indent=1)
    return ruta


def argumentos(defecto=0.02):
    """Escala a partir de la línea de órdenes: python experimento.py [escala]."""
    return float(sys.argv[1]) if len(sys.argv) > 1 else defecto
