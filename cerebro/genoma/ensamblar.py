# -*- coding: utf-8 -*-
"""Reúne todos los módulos del genoma y reparte el presupuesto de neuronas."""
from . import base, cerebelo, corteza, entradas, quimica, salidas, subcortical, tronco
from .base import Genoma, N_CEREBELO, N_TOTAL


def _repartir(pobs, total):
    """Asigna `total` neuronas a `pobs` en proporción a su peso (resto mayor)."""
    suma = sum(p.n for p in pobs)
    exacto = [p.n / suma * total for p in pobs]
    enteros = [int(x) for x in exacto]
    falta = total - sum(enteros)
    orden = sorted(range(len(pobs)), key=lambda i: exacto[i] - enteros[i], reverse=True)
    for i in orden[:falta]:
        enteros[i] += 1
    for p, n in zip(pobs, enteros):
        p.n = n


def construir_genoma(aprende=True):
    """aprende=False: el genoma anterior a los cambios de genoma/aprendizaje.py (los cerebros guardados con él)."""
    from . import aprendizaje
    G = Genoma()
    G.aprende = bool(aprende)
    modulos = (entradas, corteza, subcortical, tronco, cerebelo, salidas)
    for m in modulos:
        m.poblaciones(G)
    if aprende:
        aprendizaje.poblaciones(G)
    # ---- presupuesto: el cerebelo suma exactamente N_CEREBELO y el total N_TOTAL
    pobs = list(G.pobs.values())
    granulos = [p for p in pobs if p.ajustable == 'cerebelo']
    neocorteza = [p for p in pobs if p.ajustable == 'corteza']
    fijo_cb = sum(p.n for p in pobs if p.division == 'cerebelo' and not p.ajustable)
    _repartir(granulos, N_CEREBELO - fijo_cb)
    fijo_resto = sum(p.n for p in pobs if p.division != 'cerebelo' and not p.ajustable)
    _repartir(neocorteza, N_TOTAL - N_CEREBELO - fijo_resto)
    for p in pobs:
        p.n = int(p.n)
    assert sum(p.n for p in pobs) == N_TOTAL
    for m in (corteza, subcortical, tronco, cerebelo):
        m.conexiones(G)
    if aprende:
        aprendizaje.conexiones(G)
    G.quimica = quimica
    G.resolver()
    return G


def resumen(G):
    """Recuento de neuronas por división y papel (a escala 1)."""
    out = {'total': 0}
    for p in G.pobs.values():
        out['total'] += p.n
        clave = p.division if p.rol == 'interna' else p.rol
        out[clave] = out.get(clave, 0) + p.n
    out['poblaciones'] = len(G.pobs)
    out['proyecciones'] = len(G.proys)
    return out


__all__ = ['construir_genoma', 'resumen', 'base']
