# -*- coding: utf-8 -*-
"""P111. ¿Qué podrían aprender las microzonas del cerebelo de la guía del maestro, y cuánto mandan sobre el músculo?

    python p111_zonas.py grabar SALIDA [lecciones=andar,comer,mirar] [episodios=2] [alfa=1] [muestra=3000]
        Vive las lecciones con el maestro llevando el cuerpo y apunta cada 50 ms lo que pide, lo que intenta el
        cerebro, las espigas de cada eslabón de la microzona y las de una muestra de las granulosas que le llegan.
        Sin aprendizaje: es una medida.

    python p111_zonas.py pulsos SALIDA [segundos=240] [fuerza=6] [donde=purkinje|nucleo|m1|pesos] [quieto=15]
        Identificación del sistema: cada 0,5 s, a cada microzona le toca al azar una corriente +F, 0 o -F.  Con eso
        se saca cuánto y cuándo mueve cada microzona cada eslabón y la intención de cada articulación.  Los primeros
        `quieto` segundos, sin corriente: el temblor del cuerpo en reposo.  Con donde=pesos no hay corriente: a todas las
        fibras paralelas de cada zona se les pone el peso máximo (+), el de nacer (0) o ninguno (-).  Es todo lo que la
        plasticidad puede llegar a mandar.

ESCALA, DISPOSITIVO, PLANTILLA y CEREBRO_GUIA, por el entorno, como en p38.  Los datos van a datos/SALIDA.npz.
"""
import json
import os
import sys
import time

import numpy as np

from p38_imitacion import DATOS, Grabadora, grupos, preparar

from cerebro.genoma.aprendizaje import ORDEN                    # noqa: E402
from entrenamiento.lecciones import LECCIONES                   # noqa: E402


def granulosas(c, por_lado, rng):
    """Una muestra de las granulosas que hacen sinapsis con las microzonas de cada lado."""
    r = c.red
    c.al_dia('syn_tgt', 'syn_cnt')
    out = []
    for h in 'ID':
        ids = []
        for q, pr in enumerate(r.proys):
            if pr.destino == f'cbl.zonas.{h}.purkinje' and pr.regla == 'cerebelo':
                a, n = int(r.pop_ini[r.pr_src[q]]), int(r.pop_n[r.pr_src[q]])
                cnt = r.syn_cnt[r.pr_coff[q]:r.pr_coff[q] + n]
                ids.append(a + np.nonzero(cnt)[0])
        ids = np.concatenate(ids)
        out.append(np.sort(rng.choice(ids, min(por_lado, ids.size), replace=False)))
        print(f'granulosas que llegan a las microzonas {h}: {ids.size}', flush=True)
    return out


class Granulosas:
    """Espigas por tic de una muestra de granulosas.  No llevan cuenta propia (van por eventos): se leen del anillo de
    espigas, que guarda los últimos 128 ms."""

    def __init__(self, c, ids):
        r = c.red
        self.c, self.ids = c, ids
        self.sitio = np.full(int(r.pop_ini[-1] + r.pop_n[-1]), -1, np.int64)
        self.sitio[ids] = np.arange(ids.size)
        self.pobs = [p for p in range(r.n_pop) if ((ids >= r.pop_ini[p]) & (ids < r.pop_ini[p] + r.pop_n[p])).any()]

    def leer(self, ms=50):
        c, r = self.c, self.c.red
        ranuras = [(c.t - 1 - k) & (c.red.r_anillo - 1) for k in range(ms)]
        if c.gpu is not None:
            c.gpu.anillo_reciente(ranuras)
        n = np.zeros(self.ids.size, np.int64)
        for s in ranuras:
            for p in self.pobs:
                j = self.sitio[r.anillo[s, r.anillo_off[s, p]:r.anillo_off[s, p + 1]]]
                np.add.at(n, j[j >= 0], 1)
        return np.minimum(n, 255).astype(np.uint8)


def grabar(salida, op):
    cu, s = preparar('')
    c, r = cu.c, cu.c.red
    G = grupos(r)
    muestra = granulosas(c, int(op.get('muestra', 3000)), np.random.default_rng(4))
    gr = Grabadora(s, G)
    lector = Granulosas(c, np.concatenate(muestra))
    espigas = []
    nombres = op.get('lecciones', 'andar,comer,mirar').split(',')
    alfa = float(op.get('alfa', 1.0))
    aprende = op.get('aprende', '0') == '1'
    res = []
    for li, nombre in enumerate(nombres):
        for ep in range(int(op.get('episodios', 2))):
            lec = LECCIONES[nombre](s.m, np.random.default_rng(1000 + ep))
            gr.enganchar(lec, li, ep)
            tic0 = lec.tic

            def tic(accion, andado, tic0=tic0):
                tic0(accion, andado)
                espigas.append(lector.leer())
            lec.tic = tic
            t0 = time.time()
            x = s.episodio(lec, alfa, entrenar=aprende)
            res.append(x)
            print(f"{nombre:<12} ep {ep} acierto {x['acierto']} parte {x['parte']}  ({time.time() - t0:.0f} s)", flush=True)
    np.savez_compressed(os.path.join(DATOS, salida + '.npz'), filas=np.array(gr.filas, np.float32),
                        cuentas=np.array(gr.cuentas, np.int64), claves=np.array(gr.claves), tam=gr.tam,
                        granulo=np.array(espigas, np.uint8), n_I=muestra[0].size,
                        meta=json.dumps(dict(lecciones=nombres, alfa=alfa, resultados=res), ensure_ascii=False))


def pulsos(salida, op):
    cu, s = preparar('')
    c, r = cu.c, cu.c.red
    G = grupos(r)
    gr = Grabadora(s, G)
    donde, F = op.get('donde', 'purkinje'), float(op.get('fuerza', 6))
    if donde == 'm1':
        from cerebro.genoma.salidas import SEGMENTOS
        zonas = [(h, m, G[f"et_{'flex' if m.endswith('flexor') else 'ext'}_{m.rpartition('_')[0]}_{h}"]) for h in 'ID' for m in ORDEN]
        assert all(m.rpartition('_')[0] in SEGMENTOS for m in ORDEN)
    else:
        zonas = [(h, m, G[f"{'nz' if donde == 'nucleo' else 'pz'}_{m}_{h}"]) for h in 'ID' for m in ORDEN]
    rng = np.random.default_rng(11)
    c.al_dia('ibias')
    base = c.red.ibias.copy()
    if donde == 'pesos':
        c.al_dia('syn_tgt', 'syn_cnt', 'syn_w')
        zona_de = np.full(r.n_din, -1, np.int64)
        for i, (_, _, ids) in enumerate(zonas):
            zona_de[ids] = i
        trozos = []                                            # (sinapsis, zona, peso de nacer) de las fibras paralelas
        for q, pr in enumerate(r.proys):
            if '.zonas.' in pr.destino and pr.regla.startswith('cerebelo'):
                n, K = int(r.pop_n[r.pr_src[q]]), int(r.pr_K[q])
                cnt = r.syn_cnt[r.pr_coff[q]:r.pr_coff[q] + n].astype(np.int64)
                k = np.nonzero((np.arange(K)[None, :] < cnt[:, None]).ravel())[0] + int(r.pr_off[q])
                trozos.append((k, zona_de[r.syn_tgt[k]], float(r.pr_w0[q])))
    U = []
    lec = LECCIONES[op.get('leccion', 'andar')](s.m, np.random.default_rng(1000))
    lec.duracion_s = float(op.get('segundos', 240))
    gr.enganchar(lec, 0, 0)
    tic0, estado = lec.tic, dict(u=np.zeros(len(zonas)), k=0)

    def tic(accion, andado):
        tic0(accion, andado)
        U.append(estado['u'].copy())
        estado['k'] += 1
        if estado['k'] % 10 == 0 and estado['k'] >= 20 * float(op.get('quieto', 15)):
            estado['u'] = rng.integers(-1, 2, len(zonas)).astype(float)
            if donde == 'pesos':
                for k, zn, w0 in trozos:
                    r.syn_w[k] = np.float32(w0) * (1.0 + estado['u'][zn]).astype(np.float32)
                c.a_la_tarjeta('syn_w')
                return
            b = base.copy()
            for u, (_, _, ids) in zip(estado['u'], zonas):
                b[ids] += np.float32(F * u)
            c.red.ibias[:] = b
            c.a_la_tarjeta('ibias')
    lec.tic = tic
    t0 = time.time()
    c.cfg.update(eta_e=0.0, eta_i=0.0, eta_gr=0.0)            # la homeostasis tocaría ibias
    x = s.episodio(lec, float(op.get('alfa', 0.0)), entrenar=False)
    print(f'{salida}: {time.time() - t0:.0f} s', x, flush=True)
    np.savez_compressed(os.path.join(DATOS, salida + '.npz'), filas=np.array(gr.filas, np.float32),
                        cuentas=np.array(gr.cuentas, np.int64), claves=np.array(gr.claves), tam=gr.tam, U=np.array(U, np.float32),
                        zonas=np.array([f'{h}.{m}' for h, m, _ in zonas]), meta=json.dumps(dict(donde=donde, fuerza=F)))


if __name__ == '__main__':
    modo, salida = sys.argv[1], sys.argv[2]
    dict(grabar=grabar, pulsos=pulsos)[modo](salida, dict(a.split('=', 1) for a in sys.argv[3:]))
