"""P105. Trayectorias de w1 en el campo abierto de P95, sin guía ni premio.

Usa una plantilla ya desarrollada, sin crearla ni modificarla. Los tiempos
son de red. Ver las instrucciones y los límites en docs/coordinacion/ensayos/2112/.
"""
import argparse
import json
import os
from pathlib import Path
import sys
import time

import numpy as np

from medidas_marcha import medir, por_ventanas

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ))
TIC = 0.05


def preparar(plantilla, semilla):
    from cerebro.interfaz.__main__ import cerebro_adulto, leer_meta
    from entrenamiento.__main__ import _cuerpo
    from entrenamiento.mundo import Mundo
    from entrenamiento.sesion import PRESION_TONICA

    meta = leer_meta(plantilla)
    if meta.get('variante') != 'aprende' or float(meta['escala']) != 0.1:
        raise ValueError('Se requiere una plantilla w1 al 10 % con metadatos')
    estado = json.loads((plantilla / 'cerebro.json').read_text(encoding='utf-8'))
    if estado['fase'] != 'adulto' or estado.get('memoria'):
        raise ValueError('Se requiere el adulto sin entrenar de P40')
    c = cerebro_adulto(carpeta=str(plantilla), hilos=int(os.environ.get('HILOS', 4)),
                       dispositivo='cpu', verbose=False)
    if c._mapa is None or c._expl is None or c._k_cons != 0 or c._mapa['w'].size != 160:
        raise ValueError('Se requiere mapa y tono sin consigna, como en mapa6')
    cu = _cuerpo(c)
    c.q.plast = 2.0
    c.sueno.fija = PRESION_TONICA
    c.red.semilla = semilla
    m = Mundo(1)
    m.libre = lambda x, z: True
    m._decidir_postura = lambda: None
    m.colocar(20.0, 34.0, 0.0)
    return cu, m, dict(plantilla=plantilla.name, firma=meta['firma'], escala=c.red.escala,
                       desarrollo=int(meta['semilla']), semilla=semilla, hilos=c.red.hilos,
                       t0_ms=c.t, dispositivo=c.dispositivo, desbordes_iniciales=c.desbordes,
                       memoria=c.memoria, guia=os.environ['CEREBRO_GUIA'], mundo=1, plast=c.q.plast,
                       presion=c.sueno.fija, compresion=c.compresion_lenta)


def paso(cu, m, premio=None):
    obs = m.observar()
    if premio is not None:
        premio.observacion(obs)
    accion = cu.paso(obs)
    m.tras_accion(accion)
    cab = accion['cabeza']
    m.paso(np.stack([cu.esqueleto.q[l] for l in 'ID']),
           np.array([cab['giro'], cab['cabeceo'], cab['ladeo']]))
    return m.v * TIC


def posicion(m):
    return m.pos[0], m.pos[2], m.yaw


def pico_kib():
    """Pico de memoria del proceso en KiB, en Linux y en Windows."""
    try:
        import resource
    except ImportError:
        import ctypes
        from ctypes import wintypes

        class Memoria(ctypes.Structure):              # PROCESS_MEMORY_COUNTERS
            _fields_ = [('cb', wintypes.DWORD), ('fallos', wintypes.DWORD)] + [
                (n, ctypes.c_size_t) for n in ('pico', 'actual', 'q1', 'q2', 'q3', 'q4', 'pag', 'pico_pag')]
        m = Memoria()
        m.cb = ctypes.sizeof(m)
        k = ctypes.WinDLL('kernel32', use_last_error=True)
        k.GetCurrentProcess.restype = wintypes.HANDLE
        k.K32GetProcessMemoryInfo.argtypes = wintypes.HANDLE, ctypes.POINTER(Memoria), wintypes.DWORD
        if not k.K32GetProcessMemoryInfo(k.GetCurrentProcess(), ctypes.byref(m), m.cb):
            raise ctypes.WinError(ctypes.get_last_error())
        return m.pico // 1024
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss


def resumen(t, x, z, rumbo):
    trayectoria = t, x, z, rumbo
    total = medir(*trayectoria, giro_max_grados_s=160)
    ventanas = por_ventanas(*trayectoria, ventana_s=10)
    claves = ('longitud_m_min', 'avance_rumbo_m_min', 'avance_eje_m_min',
              'desplazamiento_m_min', 'rectitud', 'vueltas')
    valores = {k: round(total[k], 5) for k in claves}
    if ventanas:
        valores['rectitud_mediana_10s'] = round(float(np.median([v['rectitud'] for v in ventanas])), 5)
        valores['clases_10s'] = {k: sum(v['clase'] == k for v in ventanas)
                                 for k in sorted({v['clase'] for v in ventanas})}
    return valores


def guardar(salida, meta, pos, av, vigilia, **series):
    t = np.arange(len(pos)) * TIC
    x, z, rumbo = pos.T
    trayectoria = t, x, z, rumbo
    np.testing.assert_allclose(medir(*trayectoria)['avance_rumbo_m'], av.sum(), atol=1e-8)
    meta['pico_kib'] = pico_kib()
    with salida.open('xb') as f:
        np.savez_compressed(f, t=t, x=x, z=z, rumbo=rumbo, av=av, vigilia=vigilia,
                            meta=json.dumps(meta, ensure_ascii=False, allow_nan=False), **series)


def marcha(plantilla, salida, semilla, segundos):
    if salida.exists():
        raise FileExistsError(salida)
    cu, m, meta = preparar(plantilla, semilla)
    c = cu.c
    c.aprendizaje = c.estructural = False
    n = round(segundos / TIC)
    pos = np.empty((n + 1, 3))
    pos[0] = posicion(m)
    av, vigilia = np.empty(n), np.empty(n)
    inicio = time.monotonic()
    for i in range(n):
        av[i] = paso(cu, m)
        pos[i + 1] = posicion(m)
        vigilia[i] = c.sueno.vigilia
        if (i + 1) % 200 == 0:
            print(f'{i + 1}/{n} tics, {time.monotonic()-inicio:.1f} s reales', flush=True)
    meta.update(segundos=segundos, desbordes=c.desbordes, fase='base',
                medidas=resumen(np.arange(n + 1) * TIC, *pos.T))
    guardar(salida, meta, pos, av, vigilia)
    print(meta['medidas'], 'desbordes', c.desbordes, 'pico KiB', meta['pico_kib'])


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('plantilla', type=Path)
    p.add_argument('salida', type=Path)
    p.add_argument('--semilla', type=int, default=1)
    p.add_argument('--segundos', type=int, default=180)
    marcha(**vars(p.parse_args()))
