# -*- coding: utf-8 -*-
"""Utilidades comunes del estudio del aprendizaje (docs/ESTUDIO_APRENDIZAJE.md)."""
import json
import os
import sys

import numpy as np

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
if RAIZ not in sys.path:
    sys.path.insert(0, RAIZ)
DATOS = os.path.join(os.path.dirname(__file__), 'datos')
# ESCALA y DISPOSITIVO (variables de entorno) eligen el tamaño de la red y el motor: 0.02 y cpu si no se dan.
ESCALA = float(os.environ.get('ESCALA', '0.02'))
DISPOSITIVO = os.environ.get('DISPOSITIVO', 'cpu')
SUFIJO = '' if ESCALA == 0.02 else f'_e{ESCALA:g}'
# los ensayos del estudio parten de la plantilla del genoma anterior; con GENOMA=nuevo, de la del adoptado
REFERENCIA = os.path.join(RAIZ, 'resultados', f'estado_adulto_{ESCALA:g}')
if os.environ.get('GENOMA') != 'nuevo' and os.path.exists(os.path.join(RAIZ, 'resultados', 'genoma_anterior', f'estado_adulto_{ESCALA:g}')):
    REFERENCIA = os.path.join(RAIZ, 'resultados', 'genoma_anterior', f'estado_adulto_{ESCALA:g}')
PLANTILLA = REFERENCIA
if os.environ.get('PLANTILLA'):                 # un cerebro de ensayo (p40_desarrollar.py), con su CEREBRO_GUIA
    PLANTILLA = REFERENCIA = os.environ['PLANTILLA']

from cerebro import Cerebro            # noqa: E402
from cerebro import nucleo as nk       # noqa: E402

REGLAS = {nk.R_FIJA: 'fija', nk.R_STDP: 'stdp', nk.R_DA_D1: 'da_d1', nk.R_DA_D2: 'da_d2',
          nk.R_CEREBELO: 'cerebelo', nk.R_INH: 'inh'}


# Ensayo de P6 (apartado 12 del estudio): un mínimo de neuronas de dopamina por núcleo y hemisferio.
# Con la variable de entorno P6_N_DA=N, todos los guiones usan ese genoma y su cerebro adulto
# (datos/estado_p6_N, que hace p6_desarrollar.py).
# Con P6_AFER=1 el mínimo vale también para los núcleos pequeños que excitan o frenan a esas neuronas.
N_DA = int(os.environ.get('P6_N_DA', '0'))
AFER = os.environ.get('P6_AFER', '0') == '1'
ETIQUETA = f'{N_DA}a' if AFER else f'{N_DA}'
AFERENTES = ('mes.ppn.{h}.glu', 'hpt.lh.{h}.glu', 'mes.rmtg.{h}.GABA', 'gb.vta.{h}.GABA', 'gb.vp.{h}.GABA',
             'gb.snr.{h}.GABA', 'gb.stn.{h}.glu')
# Con P6_CADENA=1, toda la cadena del premio (del ganglio del gusto a las neuronas de dopamina, con lo que las
# frena) tiene el número de neuronas de la red completa, sea cual sea la escala.
CADENA = os.environ.get('P6_CADENA', '0') == '1'
GUSTO = ('ent.gusto.{h}.ganglios', 'bul.nts.{h}.gustativo')
if CADENA:
    N_DA, ETIQUETA = 1, 'cadena'
if N_DA:
    PLANTILLA = os.path.join(DATOS, f'estado_p6_{ETIQUETA}')

# Ensayo de la vía del premio: P7="base=0.3,wd=3,kda=0.5,tasa=2" cambia, en un genoma de prueba,
#   base  la tasa de reposo (Hz) de las fibras del gusto (3 en el genoma)
#   wd    multiplica el peso del dulce y el umami (tracto solitario -> hipotálamo lateral y pedunculopontino)
#   kda   multiplica el peso del pedunculopontino y del hipotálamo lateral sobre las neuronas de dopamina
#   tasa  la tasa de reposo (Hz) del pedunculopontino y del hipotálamo lateral glutamatérgicos (5 en el genoma)
P7 = dict(x.split('=') for x in os.environ.get('P7', '').split(',') if '=' in x)
P7 = {k: float(v) for k, v in P7.items()}
if P7:
    ETIQUETA = (ETIQUETA + '_' if N_DA else '') + 'via_' + '_'.join(f'{k}{v:g}' for k, v in sorted(P7.items()))
    PLANTILLA = os.path.join(DATOS, f'estado_p7_{ETIQUETA}{SUFIJO}')

# Ensayo de la causa 4 (que el movimiento nazca arriba): P15="kruido=3,cst=2,..." cambia
#   kruido  el umbral de reclutamiento de los músculos, en desviaciones del ruido de disparo (0,5 en el cuerpo)
#   cst     multiplica el peso de la corteza motora (M1) sobre las motoneuronas
#   motoh   la velocidad de la homeostasis de las motoneuronas (1 en el genoma; 0 la quita)
#   cstsig  la dispersión topográfica de esa proyección (0,05 en el genoma: un músculo y sus vecinos)
#   asta    la tasa de reposo (Hz) de las interneuronas del reflejo de retirada (2 en el genoma)
#   m1da    > 0: las sinapsis excitadoras sobre la capa de salida de M1 aprenden por premio (regla de tres
#           factores, como las del estriado) con esa tasa relativa, en vez de por coincidencia
#   ba, bc, bd   la capa de salida de M1 dispara en ráfagas largas: parámetros a, c y d de Izhikevich (la
#           recuperación lenta, a = 0,002, da ráfagas de unas 10 espigas separadas por silencios de segundos)
#   motoruido    el factor del ruido de fondo de las motoneuronas del cuerpo (1 en el genoma): con menos ruido
#           propio, lo que disparan es lo que les llega
#   m1h     la velocidad de la homeostasis de la capa de salida de M1 en el adulto (1 en el genoma)
#   vl      multiplica el peso del tálamo motor sobre M1
P15 = dict(x.split('=') for x in os.environ.get('P15', '').split(',') if '=' in x)
P15 = {k: float(v) for k, v in P15.items()}
P15_GENOMA = {k: v for k, v in P15.items() if k != 'kruido'}
if P15_GENOMA:
    ETIQUETA += '_m_' + '_'.join(f'{k}{v:g}' for k, v in sorted(P15_GENOMA.items()))
    PLANTILLA = os.path.join(DATOS, f'estado_p15_{ETIQUETA}{SUFIJO}')


def _premotora(G, P):
    """Ensayo: una capa de interneuronas premotoras en la médula, entre la corteza motora y las motoneuronas.

    Un grupo excitador por músculo (primero los diez flexores, de pie a mano, y después los diez extensores),
    con excitación recurrente dentro del grupo, que manda con fuerza sobre las motoneuronas de su músculo, y un
    grupo de interneuronas inhibidoras Ia que frena al antagonista (a sus motoneuronas y a su grupo premotor):
    el medio centro de la médula.  La corteza motora deja de ir directa a las motoneuronas y llega a esta capa
    con dos mapas del cuerpo seguidos, el de los flexores y el de los extensores.  El núcleo rojo llega a los
    flexores del brazo.

    P15: pm (peso premotora -> motoneuronas, x 0,25), pmrec (peso de la recurrencia, x 0,10), pmcst (peso de la
    corteza, x 0,10), pminh (peso de la inhibición recíproca, x 0,20), pmtasa (tasa de reposo, Hz), pmk (sinapsis
    recurrentes por neurona), pmh (velocidad de su homeostasis en el adulto)."""
    from cerebro.genoma.salidas import SEGMENTOS
    from cerebro.genoma.tronco import musculo
    orden = [f'{x}_flexor' for x in SEGMENTOS] + [f'{x}_extensor' for x in SEGMENTOS]
    pm, ia = 'med.premotora.{h}.glu', 'med.ia.{h}.GABA'
    G.pob(pm, 'GLU', 1000, 'medula_espinal', grupos=orden, forma='columna', n_min=4, tasa=P.get('pmtasa', 1.5),
          homeostasis=P.get('pmh', 1.0),
          doc='interneuronas premotoras de la médula: un grupo por músculo (flexores y después extensores)')
    G.pob(ia, 'GABA', 600, 'medula_espinal', grupos=orden, forma='columna', n_min=4, tasa=3.0,
          homeostasis=P.get('pmh', 1.0),
          doc='interneuronas inhibidoras Ia: inhibición recíproca del antagonista')
    F = dict(regla='fija')
    # la corteza motora deja la vía directa y llega a la capa premotora con dos mapas (flexores, extensores)
    G.proys = [pr for pr in G.proys if not (pr.origen.startswith('ctx.m1.') and pr.origen.endswith('.L5_ET')
                                            and pr.destino.endswith('.motoneuronas'))]
    wc = 0.10 * P.get('pmcst', 1.0)
    for lado, k in (('{c}', 12 * 0.88), ('{h}', 12 * 0.12)):
        o = 'ctx.m1.' + lado + '.L5_ET'
        G.con(o, pm, k, o=(0.0, 0.35), d=(0.0, 0.5), sigma=0.03, w=wc, via='cst sobre las premotoras de los flexores', **F)
        G.con(o, pm, k, o=(0.35, 0.7), d=(0.5, 1.0), sigma=0.03, w=wc, via='cst sobre las premotoras de los extensores', **F)
    G.con('mes.rojo.{c}.magno', pm, 4, d=(7 / 20.0, 10 / 20.0), sigma=1.0, w=0.10, via='rubroespinal (cruzado)', **F)
    # dentro de la capa: recurrencia del grupo, y freno del antagonista por las Ia
    G.con(pm, pm, P.get('pmk', 6.0), sigma=0.012, w=0.10 * P.get('pmrec', 1.0), via='recurrencia del grupo', **F)
    G.con(pm, ia, 6, sigma=0.012, w=0.15, via='local', **F)
    wi = 0.20 * P.get('pminh', 1.0)
    G.con(ia, pm, 6, o=(0.0, 0.5), d=(0.5, 1.0), sigma=0.012, w=wi, via='inhibición recíproca (medio centro)', **F)
    G.con(ia, pm, 6, o=(0.5, 1.0), d=(0.0, 0.5), sigma=0.012, w=wi, via='inhibición recíproca (medio centro)', **F)
    mot = 'sal.medular.{h}.motoneuronas'
    for j, nom in enumerate(orden):
        seg, _, tipo = nom.rpartition('_')
        ext = tipo == 'extensor'
        oj = (j / 20.0, (j + 1) / 20.0)
        G.con(pm, mot, 10, o=oj, d=musculo(seg, ext), sigma=1.0, w=0.25 * P['pm'], via='premotora -> su músculo', **F)
        G.con(ia, mot, 6, o=oj, d=musculo(seg, not ext), sigma=1.0, w=wi, via='inhibición recíproca', **F)
    G.resolver()


def genoma():
    G = _genoma()
    if not P15_GENOMA:
        return G
    if G is None:
        from cerebro.genoma import construir_genoma
        G = construir_genoma(aprende=False)
    for pr in G.proys:
        if 'cst' in P15 and pr.origen.startswith('ctx.m1.') and pr.origen.endswith('.L5_ET') and pr.destino.endswith('.motoneuronas') \
                and pr.destino.startswith('sal.medular.'):
            pr.w *= P15['cst']
            pr.w0 = pr.w0 * P15['cst'] if pr.w0 is not None else None
        if 'cstsig' in P15 and pr.origen.startswith('ctx.m1.') and pr.origen.endswith('.L5_ET') \
                and pr.destino.startswith('sal.medular.') and pr.destino.endswith('.motoneuronas'):
            pr.sigma = P15['cstsig']
        if 'vl' in P15 and pr.origen.startswith('tal.vl.') and pr.destino.startswith('ctx.m1.'):
            pr.w *= P15['vl']
            pr.w0 = pr.w0 * P15['vl'] if pr.w0 is not None else None
    if 'm1da' in P15 or 'm1h' in P15:
        for h in 'ID':
            if 'm1h' in P15:
                G.pobs[f'ctx.m1.{h}.L5_ET'].homeostasis = P15['m1h']
        if P15.get('m1da'):
            for pr in G.proys:
                if pr.destino in ('ctx.m1.I.L5_ET', 'ctx.m1.D.L5_ET') and pr.regla == 'stdp':
                    pr.regla = 'da'
                    pr.w0 = 0.35 * pr.w
                    pr.eta = 0.02 * P15['m1da']
    if 'ba' in P15:
        import dataclasses
        from cerebro.genoma import base as _gb
        _gb.TIPOS['PIR_ET_R'] = dataclasses.replace(
            _gb.TIPOS['PIR_ET'], nombre='PIR_ET_R',
            abcd=(P15['ba'], 0.2, P15.get('bc', -50.0), P15.get('bd', 0.5)))
        for h in 'ID':
            G.pobs[f'ctx.m1.{h}.L5_ET'].tipo = 'PIR_ET_R'
    if 'motoruido' in P15:
        import dataclasses
        from cerebro.genoma import base as _gb
        _gb.TIPOS['MOTO_S'] = dataclasses.replace(_gb.TIPOS['MOTO'], nombre='MOTO_S', ruido=P15['motoruido'])
        for h in 'ID':
            G.pobs[f'sal.medular.{h}.motoneuronas'].tipo = 'MOTO_S'
    if P15.get('pm'):
        _premotora(G, P15)
    if 'asta' in P15:
        for h in 'ID':
            G.pobs[f'med.asta.{h}.flexora'].tasa = P15['asta']
    if 'motoh' in P15:
        for h in 'ID':
            G.pobs[f'sal.medular.{h}.motoneuronas'].homeostasis = P15['motoh']
    return G


def _genoma():
    """None (el genoma del proyecto) o, con P6_N_DA, el mismo con ese mínimo de neuronas de dopamina."""
    from cerebro.genoma import construir_genoma
    if not N_DA and not P7:
        # los ensayos de este estudio parten del genoma anterior; GENOMA=nuevo usa el adoptado (genoma/aprendizaje.py)
        return None if os.environ.get('GENOMA') == 'nuevo' else construir_genoma(aprende=False)
    G = construir_genoma(aprende=False)
    if P7:
        for h in 'ID':
            if 'base' in P7:
                G.pobs[f'ent.gusto.{h}.ganglios'].extra['tasa_base'] = P7['base']
            if 'tasa' in P7:
                G.pobs[f'mes.ppn.{h}.glu'].tasa = P7['tasa']
                G.pobs[f'hpt.lh.{h}.glu'].tasa = P7['tasa']
        n = 0
        for pr in G.proys:
            if 'wd' in P7 and pr.origen.startswith('bul.nts.') and pr.origen.endswith('.gustativo') \
                    and (pr.destino.endswith('hpt.lh.I.glu') or pr.destino.endswith('hpt.lh.D.glu')
                         or pr.destino.endswith('.ppn.I.glu') or pr.destino.endswith('.ppn.D.glu')):
                pr.w *= P7['wd']
                pr.w0 = pr.w0 * P7['wd'] if pr.w0 is not None else None     # las sinapsis fijas se quedan en w0
                n += 1
            if 'kda' in P7 and pr.destino.endswith('.DA') and (pr.origen.startswith('mes.ppn.') and pr.origen.endswith('.glu')
                                                               or pr.origen.startswith('hpt.lh.') and pr.origen.endswith('.glu')):
                pr.w *= P7['kda']
                pr.w0 = pr.w0 * P7['kda'] if pr.w0 is not None else None
                n += 1
        if not N_DA:
            return G
    if CADENA:
        for nom in ('gb.snc.{h}.DA', 'gb.vta.{h}.DA') + AFERENTES + GUSTO:
            for h in 'ID':
                p = G.pobs[nom.format(h=h)]
                if p.grupos:
                    p.n = int(round(p.n / ESCALA))        # los grupos se reparten p.n * escala
                else:
                    p.n_min = p.n
        return G
    nucleos = ('gb.snc.{h}.DA', 'gb.vta.{h}.DA') + (AFERENTES if AFER else ())
    for nom in nucleos:
        for h in 'ID':
            G.pobs[nom.format(h=h)].n_min = max(N_DA, G.pobs[nom.format(h=h)].n_min)
    return G


def cerebro(carpeta=None, hilos=3):
    c = Cerebro(escala=ESCALA, semilla=1, hilos=hilos, verbose=False, dispositivo=DISPOSITIVO, genoma=genoma())
    c.cargar(carpeta or PLANTILLA)
    return c


def sinapsis(c, q):
    """(clave, w_rel, e) de las sinapsis de la proyección q; clave = origen * N + destino."""
    r = c.red
    S = int(r.pr_src[q])
    nS, K, off, coff, eoff = int(r.pop_n[S]), int(r.pr_K[q]), int(r.pr_off[q]), int(r.pr_coff[q]), int(r.pr_eoff[q])
    cnt = r.syn_cnt[coff:coff + nS].astype(np.int64)
    n = int(cnt.sum())
    if n == 0:
        z = np.zeros(0)
        return z.astype(np.int64), z, z
    s = np.repeat(np.arange(nS, dtype=np.int64), cnt)
    k = np.arange(n, dtype=np.int64) - np.repeat(np.cumsum(cnt) - cnt, cnt)
    idx = off + s * K + k
    clave = s * np.int64(r.N) + r.syn_tgt[idx].astype(np.int64)
    e = r.syn_e[eoff + s * K + k] if eoff >= 0 else np.zeros(n, np.float32)
    return clave, r.syn_w[idx] / r.pr_wmax[q], e


def guardar(nombre, obj):
    os.makedirs(DATOS, exist_ok=True)
    with open(os.path.join(DATOS, nombre + '.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)


def preparar_cuerpo():
    """Cambios del cuerpo que pide la variable P15 (ensayo de la causa 4); sin ella no hace nada."""
    if 'kruido' in P15:
        from cerebro.interfaz import efectores
        efectores.Musculos.K_RUIDO = P15['kruido']
