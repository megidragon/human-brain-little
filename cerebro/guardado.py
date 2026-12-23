# -*- coding: utf-8 -*-
"""
Guardar un cerebro de una vez.

Un estado son unos treinta archivos (cientos de megas a escalas grandes) y el proceso que lo escribe puede
morir a medias: el servidor de Minecraft mata al cerebro que tarda en cerrar, se va la luz, se llena el disco.
Escritos en su sitio, quedaría una mezcla de dos instantes que se carga sin protestar.  Por eso:

  1. todo se escribe aparte, en la subcarpeta PROVISIONAL de la carpeta del estado;
  2. cuando está entero en el disco se deja en ella el archivo LISTO, con la lista de lo escrito;
  3. y entonces cada archivo pasa a su sitio.

Si se corta antes de (2), queda el estado anterior y lo provisional se tira en el guardado siguiente.  Si se
corta en (3), `completar` termina de pasar lo que falta: se llama antes de leer y antes de guardar.
"""
import json
import os
import shutil
import time

PROVISIONAL = '.guardando'
LISTO = 'listo.json'


def _al_disco(ruta):
    with open(ruta, 'rb+') as f:
        os.fsync(f.fileno())


def _pasar(a, b, intentos=40, espera_s=0.05):
    """Mueve el archivo a sobre b.  En Windows no se puede mientras otro programa lee b (el panel, una copia de
    versiones.py): se espera un poco y, si no lo suelta, se copia encima."""
    for _ in range(intentos):
        try:
            os.replace(a, b)
            return
        except PermissionError:
            time.sleep(espera_s)
    shutil.copyfile(a, b)
    os.remove(a)


def completar(carpeta):
    """Termina un guardado que se quedó a medio pasar a su sitio.  Devuelve True si lo había."""
    prov = os.path.join(carpeta, PROVISIONAL)
    listo = os.path.join(prov, LISTO)
    if not os.path.exists(listo):
        return False
    with open(listo, encoding='utf-8') as f:
        lista = json.load(f)
    for nombre in lista['archivos']:
        a = os.path.join(prov, nombre)
        if os.path.exists(a):
            _pasar(a, os.path.join(carpeta, nombre))
    for nombre in lista['sobran']:
        b = os.path.join(carpeta, nombre)
        if os.path.exists(b):
            os.remove(b)
    os.remove(listo)
    shutil.rmtree(prov, ignore_errors=True)
    return True


def guardar(carpeta, escribir, opcionales=()):
    """Guarda en `carpeta` lo que escribir(ruta) deje en la carpeta `ruta`.

    opcionales: archivos que este estado puede no tener; si no los escribe y en la carpeta hay uno de un guardado
    anterior, se quita (era de otro cerebro o de otros ajustes)."""
    os.makedirs(carpeta, exist_ok=True)
    completar(carpeta)
    prov = os.path.join(carpeta, PROVISIONAL)
    if os.path.exists(prov):
        shutil.rmtree(prov)
    os.makedirs(prov)
    try:
        escribir(prov)
        archivos = sorted(os.listdir(prov))
        for nombre in archivos:
            _al_disco(os.path.join(prov, nombre))
        listo = os.path.join(prov, LISTO)
        with open(listo + '.tmp', 'w', encoding='utf-8') as f:
            json.dump(dict(archivos=archivos, sobran=[n for n in opcionales if n not in archivos]), f)
            f.flush()
            os.fsync(f.fileno())
        os.replace(listo + '.tmp', listo)
    except BaseException:
        shutil.rmtree(prov, ignore_errors=True)
        raise
    completar(carpeta)
