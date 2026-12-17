# -*- coding: utf-8 -*-
"""Causa 7, eslabón a eslabón: ¿escribe el emparejamiento olor-gota en las entradas del accumbens?

    PLANTILLA=carpeta [CEREBRO_ENSAYO=...] python p48_pesos_valor.py [ensayos=20] [control=1]
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import p42_general as B                                                                    # noqa: E402

VIAS = [('bulbo -> dMSN', 'olf.bulbo.*.mitral', 'gb.accumbens.*.dMSN'), ('bulbo -> iMSN', 'olf.bulbo.*.mitral', 'gb.accumbens.*.iMSN'),
        ('amígdala -> dMSN', 'amg.bla.*.pir', 'gb.accumbens.*.dMSN'), ('subículo -> dMSN', 'hip.sub.*.pir', 'gb.accumbens.*.dMSN'),
        ('corteza L5_IT -> dMSN', 'ctx.*.L5_IT', 'gb.accumbens.*.dMSN')]


def main(op):
    from cerebro.interfaz.__main__ import cerebro_adulto
    from cerebro.sueno import PRESION_TONICA
    from entrenamiento.__main__ import _cuerpo
    c = cerebro_adulto(carpeta=os.environ['PLANTILLA'], dispositivo=B.DISPOSITIVO, hilos=6)
    cu = _cuerpo(c)
    c.q.plast = 2.0
    c.sueno.fija = PRESION_TONICA
    control = bool(int(op.get('control', 0)))
    gota0 = 140 if control else 80
    gris = {'vista': B.vista(B.GRIS)}
    for _ in range(200):
        cu.paso(gris)
    # qué células mitrales responden al olor (4 presentaciones sin gota)
    r = c.red
    c.al_dia('cuenta')
    N = r.cuenta.size
    on, off = np.zeros(N), np.zeros(N)
    for _ in range(4):
        a = np.asarray(r.cuenta, float).copy()
        for _ in range(40):
            cu.paso(dict(gris, olfato={'vainilla': 0.8}))
        c.al_dia('cuenta'); b = np.asarray(r.cuenta, float).copy()
        for _ in range(60):
            cu.paso(gris)
        c.al_dia('cuenta'); d = np.asarray(r.cuenta, float).copy()
        on += b - a
        off += (d - b) * 40 / 60
    z = (on - off) / np.sqrt(on + off + 1)
    antes = {n: c.sinapsis_de(o, d)[0].copy() for n, o, d in VIAS}
    # por glomérulo: cuánto responde al olor y el peso de sus sinapsis sobre las dMSN
    glom = sorted({g for n in r.nombres if n.startswith('olf.bulbo.') and n.endswith('.mitral') for g, _, _ in r.grupos.get(n, [])})
    zg = {}
    for g in glom:
        v = []
        for i in c.ids('olf.bulbo.*.mitral'):
            for gg, a_, b_ in r.grupos.get(r.nombres[i], []):
                if gg == g:
                    v.append(z[r.pop_ini[i] + a_:r.pop_ini[i] + b_])
        zg[g] = float(np.concatenate(v).mean())
    wg0 = {g: c.sinapsis_de('olf.bulbo.*.mitral', 'gb.accumbens.*.dMSN', grupo=g)[0].mean() for g in glom}
    if op.get('coincidencia'):
        from cerebro.genoma.aprendizaje import MEMORIA
        c.activar_memoria(**dict(MEMORIA, coincidencia=True))
    lento0 = c.peso_lento.copy()
    perm = []
    for e in range(int(op.get('ensayos', 20))):
        for j in range(200):
            o = dict(gris)
            if 40 <= j < (80 if control else 90):
                o['olfato'] = {'vainilla': 0.8}
            if gota0 <= j < gota0 + 10:
                o['gusto'] = {'dulce': 0.8}
            cu.paso(o)
            perm.append(float(np.mean(c.permiso)) if getattr(c, 'permiso', None) is not None else 0.0)
    print(('CONTROL (desparejado)' if control else 'EMPAREJADO') + f': permiso medio {np.mean(perm):.2f}')
    for n, o, d in VIAS:
        w, e = c.sinapsis_de(o, d)
        a0 = antes[n]
        print(f'  {n:<22} n {a0.size:6d} -> {w.size:6d}  w/wmax media {a0.mean():.3f} -> {w.mean():.3f}  percentil 90: {np.percentile(a0, 90):.3f} -> '
              f'{np.percentile(w, 90):.3f}  por encima de 0,8: {100 * np.mean(a0 > 0.8):.1f} % -> {100 * np.mean(w > 0.8):.1f} %  '
              f'traza media {0.0 if e is None else float(e.mean()):+.4f}')
    wg1 = {g: c.sinapsis_de('olf.bulbo.*.mitral', 'gb.accumbens.*.dMSN', grupo=g)[0].mean() for g in glom}
    orden = sorted(glom, key=lambda g: -zg[g])
    si, no = orden[:4], orden[4:]
    print('  bulbo -> dMSN por glomérulo: los 4 que más responden al olor (z ' + ', '.join(f'{zg[g]:.1f}' for g in si) + '): cambio de peso '
          f'{np.mean([wg1[g] - wg0[g] for g in si]):+.4f};  los otros {len(no)}: {np.mean([wg1[g] - wg0[g] for g in no]):+.4f}')
    dl = c.peso_lento - lento0
    print(f'  peso lento de todo el cerebro: cambio absoluto medio {np.abs(dl).mean():.5f}')
    ids = c.ids('olf.bulbo.*.mitral')
    zz = np.concatenate([z[r.pop_ini[i]:r.pop_ini[i] + r.pop_n[i]] for i in ids])
    print(f'  células mitrales que responden al olor (z > 2,5): {100 * np.mean(zz > 2.5):.0f} %')


if __name__ == '__main__':
    main(dict(a.split('=', 1) for a in sys.argv[1:] if '=' in a))
