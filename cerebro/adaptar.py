# -*- coding: utf-8 -*-
"""
Adaptar un cerebro guardado a un cambio del genoma que no toca la estructura de la red.

Un estado guardado solo se carga con el genoma que lo produjo (Red.firma).  Algunos cambios del genoma
dejan la estructura igual (las mismas poblaciones, con las mismas neuronas, y las mismas proyecciones) y
cambian solo cómo responden algunos núcleos: los receptores, las tasas objetivo o el ruido.  Con ellos, el
cerebro puede seguir con lo que ha aprendido.  Se carga con el genoma nuevo y esos núcleos se recalibran
como al madurar (Cerebro.madurar):
- en reposo y con la química en su nivel tónico;
- con la homeostasis rápida solo en ellos, mientras el resto de la red, el aprendizaje y el cableado se
  quedan quietos;
- al final, los que liberan moduladores toman su nueva tasa de reposo como referencia tónica
  (NeuroQuimica.calibrar).
Las sinapsis no cambian.  Si el cambio toca pesos de sinapsis fijas, esto no basta: hay que cambiarlos aparte.

    python -m cerebro.adaptar ORIGEN DESTINO [--poblaciones "PATRÓN ..."] [--hilos N]

ORIGEN y DESTINO son carpetas de estado guardado (Cerebro.guardar), y DESTINO no debe existir.  Por omisión
recalibra los núcleos del interruptor sueño-vigilia.  Copia también lo que hay en ORIGEN y no es del cerebro,
como el estado del cuerpo (cuerpo.json).  Corre en la CPU.  Si los vectores guardados no tienen la forma
de la red nueva, la estructura cambió y no se puede adaptar: hace falta un cerebro nuevo.
"""
import argparse
import os
import shutil
import sys

import numpy as np

# los núcleos del interruptor sueño-vigilia: los que crea el genoma con INTERRUPTOR (genoma/subcortical.py y
# genoma/tronco.py)
INTERRUPTOR = ('hpt.vlpo.* hpt.lh.*.ORX hpt.tmn.* pon.lc.* mes.rafe_dorsal.* mes.rafe_mediano.* '
               'bul.rafe_magno.* mes.ppn.*.ACh prb.ch4.*.ACh')
TRAMO_MS = 6000          # como Cerebro.madurar: 6 s con la homeostasis rápida y 6 s más lenta, midiendo


def adaptar(origen, destino, poblaciones=INTERRUPTOR, hilos=None, informe=print):
    """Devuelve {población: (tasa de reposo antes, después)} en Hz."""
    from .simulador import Cerebro
    if os.path.exists(destino):
        raise FileExistsError(f'{destino} ya existe')
    with open(os.path.join(origen, 'meta.txt'), encoding='utf-8') as f:
        meta = dict(l.strip().split('=', 1) for l in f if '=' in l)
    from .genoma import construir_genoma
    c = Cerebro(escala=float(meta['escala']), semilla=int(meta['semilla']), hilos=hilos, verbose=False,
                genoma=construir_genoma(aprende='variante' in meta),
                dispositivo='cpu')
    firma = c.red.firma()
    c.cargar(origen, firma=False)
    if c.fase != 'adulto':
        raise ValueError('solo se adapta un cerebro adulto')
    r, q = c.red, c.q
    ids = c.ids(poblaciones)
    if len(ids) == 0:
        raise ValueError(f'ninguna población casa con {poblaciones!r}')

    def tasas(ms):
        p0 = r.pop_cuenta.copy()
        c.avanzar(ms)
        return (r.pop_cuenta - p0) / (np.maximum(r.pop_n, 1) * ms * 1e-3)

    guardado = (r.pp_hf.copy(), r.pr_eta.copy(), r.pr_fda.copy(), dict(c.cfg), c.aprendizaje, c.estructural)
    r.pp_hf[:] = 0.0
    r.pp_hf[ids] = 1.0
    c.aprendizaje = c.estructural = False
    c.reposo()
    q.a_tonico()
    antes = tasas(2000)
    c.cfg.update(eta_e=0.08, eta_i=0.6, eta_gr=0.0)
    c.avanzar(TRAMO_MS)
    c.cfg.update(eta_e=0.04, eta_i=0.3)
    despues = tasas(TRAMO_MS)
    # la referencia tónica nueva, solo en los recalibrados (la de NeuroQuimica.calibrar)
    r0 = q.r0_f.copy()
    q.calibrar(despues)
    q.r0_f = np.where(np.isin(np.asarray(q.fuentes), ids), q.r0_f, r0)
    hf, eta, fda, cfg, c.aprendizaje, c.estructural = guardado
    r.pp_hf[:] = hf
    r.pr_eta[:] = eta
    r.pr_fda[:] = fda
    c.cfg.clear()
    c.cfg.update(cfg)
    c.guardar(destino)
    for nombre in sorted(os.listdir(origen)):
        a, b = os.path.join(origen, nombre), os.path.join(destino, nombre)
        if os.path.isfile(a) and not os.path.exists(b):
            shutil.copy2(a, b)
    cambios = {r.nombres[i]: (float(antes[i]), float(despues[i])) for i in ids}
    if informe:
        informe(f'firma {meta.get("firma", "?")[:12]} -> {firma[:12]}; reposo antes -> después (objetivo):')
        for i in ids:
            informe(f'   {r.nombres[i]:24s} {antes[i]:5.2f} -> {despues[i]:5.2f} Hz ({r.pp_obj[i]:.1f})')
    return cambios


def main(argv=None):
    p = argparse.ArgumentParser(description='Adapta un cerebro guardado a un genoma nuevo con la misma estructura.')
    p.add_argument('origen')
    p.add_argument('destino')
    p.add_argument('--poblaciones', default=INTERRUPTOR, help='patrones de las poblaciones que se recalibran')
    p.add_argument('--hilos', type=int)
    a = p.parse_args(argv)
    try:
        adaptar(a.origen, a.destino, a.poblaciones, a.hilos)
    except (ValueError, FileExistsError) as e:
        sys.exit(f'no se puede adaptar: {e}')
    print(f'adaptado: {a.destino}')


if __name__ == '__main__':
    main()
