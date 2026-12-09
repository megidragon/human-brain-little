# -*- coding: utf-8 -*-
"""
Experimento 4 · Aprendizaje biológico.

    python experimentos/aprendizaje.py [escala] [ensayos] [partes]

`partes` es opcional: «ABC» (por omisión) o las letras de las partes que se
quieren repetir, por ejemplo «C»; el resto del informe se conserva.

La red no aprende por retropropagación: cada sinapsis cambia con lo que tiene
a mano (su actividad pre y postsináptica) y con las señales químicas que
difunden por su región.  Aquí se ponen a prueba las tres formas de aprendizaje
del modelo, siempre partiendo del mismo cerebro adulto:

A) Dopamina como tercer factor (aprendizaje por refuerzo) y los dos papeles
   de la serotonina (oponente aversivo y «paciencia»).  Experimento clásico de
   emparejamiento: se estimula la corteza motora (actividad pre y
   postsináptica en la vía corticoestriatal) y después llega una consecuencia:
   recompensa (sabor dulce -> ráfaga de dopamina), castigo (amargo -> pausa de
   dopamina) o una ráfaga de serotonina (estimulación del rafe dorsal).  En
   cada ensayo una corteza se estimula justo antes de la consecuencia (vía
   «inmediata») y la otra 0,3 s antes (vía «retrasada»).
B) Cerebelo: la fibra trepadora como señal de error (aprendizaje supervisado).
C) Acetilcolina y noradrenalina como puerta de la plasticidad hebbiana (STDP)
   de la corteza.
"""
import json
import os
import sys
import time
from collections import OrderedDict

import numpy as np

from comun import RESULTADOS, Banco, argumentos, ensayos, escribir, guardar_json

I_EST = 4.0                    # corriente de estimulación (unidades de Izhikevich)
T_ESTAB = 1500                 # ms para que un fármaco o una lesión se asienten
M1 = {'I': 'ctx.m1.I.L5_IT ctx.m1.I.L5_ET', 'D': 'ctx.m1.D.L5_IT ctx.m1.D.L5_ET'}
RAFE = 'mes.rafe_dorsal.M.5HT'
TRAZA_CORTA = 180.0     # ms: vida de la traza de elegibilidad con la serotonina en su mínimo (600 ms × 0,3)
VIAS = OrderedDict([
    ('inmediata', ('M1 derecha → putamen derecho (estimulada a la vez que llega la consecuencia)',
                   M1['D'], 'gb.putamen.D.')),
    ('retrasada', ('M1 izquierda → putamen izquierdo (su estímulo acaba 0,3 s antes de la consecuencia)',
                   M1['I'], 'gb.putamen.I.')),
    ('vecina', ('área motora suplementaria → putamen (mismas neuronas diana, sin estimular)',
                'ctx.sma.*.L5_IT ctx.sma.*.L5_ET', 'gb.putamen.*.')),
    ('lejana', ('prefrontal dorsolateral → caudado (otro territorio, sin estimular)',
                'ctx.dlpfc.*.L5_IT ctx.dlpfc.*.L5_ET', 'gb.caudate.*.')),
])


def pct(v, b):
    return 100.0 * (v - b) / max(abs(b), 1e-9)


def miles(n):
    return f'{int(n):,}'.replace(',', '.')


# =========================================================================== A) dopamina y serotonina
def pesos_vias(c):
    out = OrderedDict()
    for clave, (_, o, d) in VIAS.items():
        for m in ('dMSN', 'iMSN'):
            w, _ = c.sinapsis_de(o, d + m)
            out[f'{clave} · {m}'] = float(w.mean())
    return out


def ensayo_refuerzo(c, consecuencia, put):
    """Un ensayo (1,8 s).  Devuelve la desviación media de dopamina (ya con el
    término oponente de la serotonina) y el nivel de serotonina del putamen
    durante la ventana de la consecuencia."""
    c.corriente(M1['I'], I_EST)
    c.avanzar(300)                                   # vía retrasada: 0 - 300 ms
    c.corriente(M1['I'], 0.0)
    c.avanzar(200)
    c.corriente(M1['D'], I_EST)                      # vía inmediata: 500 - 800 ms
    c.avanzar(100)
    if consecuencia in ('dulce', 'amargo'):          # consecuencia: 600 - 1100 ms
        c.estimular('ent.gusto.*.ganglios', grupo=consecuencia)
    elif consecuencia == 'rafe':
        c.corriente(RAFE, I_EST)
    d, s5 = [], []
    for k in range(6):
        if k == 2:
            c.corriente(M1['D'], 0.0)
        if k == 5:
            if consecuencia == 'rafe':
                c.corriente(RAFE, 0.0)
            c.reposo()
        c.avanzar(100)
        d.append(float(c.q.d_da[put].mean()))
        s5.append(c.q.nivel('5HT', 'putamen'))
    c.avanzar(600)
    return float(np.mean(d)), float(np.mean(s5))


def sondeo_m1(c):
    """Respuesta de los ganglios basales a un pulso de prueba en las dos cortezas
    motoras, con el aprendizaje congelado."""
    c.congelar(estructura=True, aprendizaje=True, homeostasis=True)
    lect = OrderedDict([('putamen derecho · dMSN', 'gb.putamen.D.dMSN'), ('putamen derecho · iMSN', 'gb.putamen.D.iMSN'),
                        ('putamen izquierdo · dMSN', 'gb.putamen.I.dMSN'), ('putamen izquierdo · iMSN', 'gb.putamen.I.iMSN')])
    pat = M1['I'] + ' ' + M1['D']
    r = ensayos(c, lambda: c.corriente(pat, I_EST), lambda: c.corriente(pat, 0.0), lect, n=5,
                ms_off=400, ms_inicio=50, ms_on=250, ms_fin=100)
    c.congelar(estructura=True, aprendizaje=False, homeostasis=True)
    return OrderedDict((k, r[k][1] - r[k][0]) for k in r)


def parte_a(B, n, L, datos, t0):
    c = B.c
    put = [c.q.c_idx[('putamen', h)] for h in ('I', 'D')]
    sin_da = lambda c: c.lesionar('gb.snc.*.DA gb.vta.*.DA', 1.0)
    sin_rafe = lambda c: c.lesionar(RAFE, 1.0)
    condiciones = OrderedDict([
        ('recompensa (dulce)', dict(cons='dulce', sondeo=True)),
        ('sin consecuencia', dict(cons=None, sondeo=True)),
        ('castigo (amargo)', dict(cons='amargo', sondeo=True)),
        ('ráfaga de serotonina (estimulación del rafe dorsal)', dict(cons='rafe')),
        ('recompensa, sin neuronas de dopamina', dict(cons='dulce', antes=sin_da)),
        ('recompensa, traza de elegibilidad corta', dict(cons='dulce', traza=TRAZA_CORTA)),
        ('sin consecuencia, traza de elegibilidad corta', dict(cons=None, traza=TRAZA_CORTA)),
        ('recompensa, sin rafe dorsal', dict(cons='dulce', antes=sin_rafe)),
        ('sin consecuencia, sin rafe dorsal', dict(cons=None, antes=sin_rafe)),
    ])
    c = B.reponer(aprendizaje=True)
    w0 = pesos_vias(c)
    s0 = sondeo_m1(c)
    res = OrderedDict()
    for nombre, cfg in condiciones.items():
        c = B.reponer(aprendizaje=True)
        if 'antes' in cfg:
            cfg['antes'](c)
            c.congelar(estructura=True, aprendizaje=True, homeostasis=True)
            c.avanzar(T_ESTAB)
            c.congelar(estructura=True, aprendizaje=False, homeostasis=True)
        d, s5 = [], []
        c.q.traza_fija = cfg.get('traza')            # contrafactual: solo cambia la vida de la traza
        try:
            for _ in range(n):
                x, y = ensayo_refuerzo(c, cfg['cons'], put)
                d.append(x)
                s5.append(y)
        finally:
            c.q.traza_fija = None
        w1 = pesos_vias(c)
        r = dict(d_da=float(np.mean(d)), s5ht=float(np.mean(s5)),
                 tau_e=float(cfg.get('traza') or c.q.TAU_ELEG * np.clip(np.mean(s5), 0.3, 3.0)),
                 cambio=OrderedDict((k, pct(w1[k], w0[k])) for k in w0))
        if cfg.get('sondeo'):
            c.avanzar(800)
            r['sondeo'] = sondeo_m1(c)
        res[nombre] = r
        print(f"A · {nombre}: inmediata dMSN {r['cambio']['inmediata · dMSN']:+.1f} % iMSN "
              f"{r['cambio']['inmediata · iMSN']:+.1f} % | retrasada dMSN {r['cambio']['retrasada · dMSN']:+.1f} % | "
              f"lejana dMSN {r['cambio']['lejana · dMSN']:+.1f} % | señal {r['d_da']:+.2f} | 5-HT {r['s5ht']:.2f} | "
              f"{time.time() - t0:.0f} s", flush=True)
    datos['A'] = dict(pesos_iniciales=w0, sondeo_inicial=s0, condiciones=res)

    L += ['## A) Dopamina: el tercer factor del aprendizaje por refuerzo', '',
          'Las sinapsis de la corteza sobre las neuronas espinosas del estriado no cambian por sí solas: la '
          'coincidencia entre la espiga presináptica y la postsináptica solo deja una **traza de elegibilidad** que se '
          'apaga en unos cientos de milisegundos. El peso cambia si, mientras la traza sigue viva, la dopamina se '
          'aparta de lo esperado: una ráfaga (mejor de lo esperado) refuerza las sinapsis elegibles de la vía directa '
          '(receptor D1) y debilita las de la indirecta (D2); una pausa (peor de lo esperado) hace lo contrario.', '',
          f'**Protocolo** ({n} ensayos de 1,8 s por condición, todas desde el mismo cerebro adulto): 0–300 ms, estímulo '
          'en la corteza motora izquierda (vía «retrasada»); 500–800 ms, estímulo en la corteza motora derecha (vía '
          '«inmediata»); 600–1100 ms, la consecuencia: sabor dulce (recompensa), sabor amargo (castigo), estimulación '
          'del rafe dorsal o nada. La dopamina es la del propio modelo: la liberan sus neuronas de la sustancia negra '
          'y del área tegmental ventral cuando el sabor llega por las vías gustativas.', '',
          '### Cambio del peso medio de cada vía (%)', '',
          '| Condición | Señal¹ | Inmediata D1 | Inmediata D2 | Retrasada D1 | Retrasada D2 | Vecina D1 | Vecina D2 '
          '| Lejana D1 | Lejana D2 |', '|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|']
    for nombre, r in res.items():
        ca = r['cambio']
        L.append(f"| {nombre} | {r['d_da']:+.2f} | " + ' | '.join(
            f"{ca[f'{v} · {m}']:+.1f}" for v in VIAS for m in ('dMSN', 'iMSN')) + ' |')
    L += ['', '¹ Señal de refuerzo media en el putamen durante la ventana de la consecuencia: desviación de la dopamina '
              'respecto de lo esperado (+1 = el doble del nivel tónico) menos el término oponente de la serotonina '
              '(la mitad de su aumento fásico).', '', 'Vías medidas:', '']
    L += [f'- **{k}**: {v[0]}; peso medio inicial (w / w_max): D1 {w0[k + " · dMSN"]:.3f}, D2 {w0[k + " · iMSN"]:.3f}.'
          for k, v in VIAS.items()]
    L += ['', '### Los dos papeles de la serotonina', '',
          '**Oponente aversivo.** En el modelo un aumento fásico de serotonina resta de la señal de refuerzo. Por eso '
          'la estimulación del rafe dorsal (fila «ráfaga de serotonina») actúa como un castigo aunque las neuronas de '
          f"dopamina no cambien su disparo: serotonina del putamen ×{res['ráfaga de serotonina (estimulación del rafe dorsal)']['s5ht']:.2f}, "
          f"señal {res['ráfaga de serotonina (estimulación del rafe dorsal)']['d_da']:+.2f}.", '',
          '**Paciencia.** La serotonina tónica alarga la vida de la traza de elegibilidad (hipótesis inspirada en los '
          'experimentos que relacionan el rafe dorsal con la capacidad de esperar una recompensa). La tabla aísla el '
          'aprendizaje debido a la recompensa restando, vía por vía, lo que cambia la misma red sin consecuencia. En '
          'la vía retrasada el estímulo acaba 0,3 s antes de que empiece la consecuencia.', '',
          '| Estado | Serotonina en el putamen (1 = tónica) | Vida de la traza (ms) | Debido a la recompensa: vía '
          'inmediata, D1 (puntos %) | Debido a la recompensa: vía retrasada, D1 (puntos %) | Retrasada / inmediata |',
          '|---|---:|---:|---:|---:|---:|']
    pares = OrderedDict([
        ('rafe intacto', ('recompensa (dulce)', 'sin consecuencia')),
        (f'rafe intacto, traza acortada a {TRAZA_CORTA:.0f} ms (contrafactual)',
         ('recompensa, traza de elegibilidad corta', 'sin consecuencia, traza de elegibilidad corta')),
        ('sin rafe dorsal (lesión)', ('recompensa, sin rafe dorsal', 'sin consecuencia, sin rafe dorsal'))])
    datos['A']['paciencia'] = OrderedDict()
    for estado, (con, sin) in pares.items():
        inm = res[con]['cambio']['inmediata · dMSN'] - res[sin]['cambio']['inmediata · dMSN']
        ret = res[con]['cambio']['retrasada · dMSN'] - res[sin]['cambio']['retrasada · dMSN']
        fr = ret / inm if abs(inm) > 0.3 else float('nan')
        datos['A']['paciencia'][estado] = dict(inmediata=inm, retrasada=ret, fraccion=fr)
        L.append(f"| {estado} | {res[con]['s5ht']:.2f} | {res[con]['tau_e']:.0f} | {inm:+.2f} | {ret:+.2f} | {fr:.2f} |")
    L += ['', f'La segunda fila es un **contrafactual**: la misma red, con la misma química y la misma actividad, en la '
              f'que solo se acorta la vida de la traza al valor que tendría sin serotonina ({TRAZA_CORTA:.0f} ms); '
              'aísla el papel de «paciencia». La tercera quita de verdad el rafe dorsal: además de acortarse la traza, '
              'desaparece el término oponente de la serotonina y cambia la propia señal de refuerzo (columna «Señal» '
              'de la primera tabla), de modo que ahí se mezclan los dos papeles.']
    L += ['', '### Consecuencia funcional', '',
          'Respuesta del putamen (Hz por encima del reposo) a un pulso de prueba en las dos cortezas motoras, con el '
          'aprendizaje congelado, antes y después del entrenamiento (5 pulsos).', '',
          '| Lectura | Antes | Tras recompensa | Tras estimular sin consecuencia | Tras castigo |',
          '|---|---:|---:|---:|---:|']
    for k in s0:
        L.append(f"| {k} | {s0[k]:+.2f} | {res['recompensa (dulce)']['sondeo'][k]:+.2f} | "
                 f"{res['sin consecuencia']['sondeo'][k]:+.2f} | {res['castigo (amargo)']['sondeo'][k]:+.2f} |")
    L.append('')


# =========================================================================== B) cerebelo
def parte_b(B, n, L, datos, t0):
    X, Y, OLIVA = 'pon.np.I.asoc', 'pon.np.D.asoc', 'bul.oliva.I.IO'
    lado = OrderedDict([('derecho (contexto + error)', 'D'), ('izquierdo (contexto sin error)', 'I')])

    def pf(c, h):
        w, _ = c.sinapsis_de(f'cbl.crusI.{h}.granulo cbl.crusII.{h}.granulo',
                             f'cbl.crusI.{h}.purkinje cbl.crusII.{h}.purkinje', regla='cerebelo')
        return w

    def sondeo(c):
        c.congelar(estructura=True, aprendizaje=True, homeostasis=True)
        out = OrderedDict()
        for pat, h in ((X, 'D'), (Y, 'I')):
            lect = OrderedDict([('granulosas', f'cbl.crusI.{h}.granulo cbl.crusII.{h}.granulo'),
                                ('Purkinje', f'cbl.crusI.{h}.purkinje cbl.crusII.{h}.purkinje'),
                                ('núcleo dentado', f'cbl.dentado.{h}.glu')])
            r = ensayos(c, lambda: c.corriente(pat, I_EST), lambda: c.corriente(pat, 0.0), lect, n=4,
                        ms_off=400, ms_inicio=50, ms_on=250, ms_fin=100)
            out[h] = OrderedDict((k, (r[k][0], r[k][1])) for k in r)
        c.congelar(estructura=True, aprendizaje=False, homeostasis=True)
        return out

    c = B.reponer(aprendizaje=True)
    w0 = {h: pf(c, h) for h in 'DI'}
    s0 = sondeo(c)
    oliva = []
    for _ in range(n):
        c.corriente(X, I_EST)
        c.avanzar(50)
        c.corriente(OLIVA, I_EST)
        m = c.medir(250)
        c.corriente(X, 0.0)
        c.avanzar(50)
        c.corriente(OLIVA, 0.0)
        oliva.append(m.tasa(OLIVA))
        c.avanzar(250)
        c.corriente(Y, I_EST)
        c.avanzar(300)
        c.corriente(Y, 0.0)
        c.avanzar(300)
    w1 = {h: pf(c, h) for h in 'DI'}
    c.avanzar(400)
    s1 = sondeo(c)
    res = OrderedDict()
    for nombre, h in lado.items():
        d = w1[h] - w0[h]
        res[nombre] = dict(sinapsis=int(d.size), w_antes=float(w0[h].mean()), w_despues=float(w1[h].mean()),
                           deprimidas=float((d < -0.05).mean()), potenciadas=float((d > 0.05).mean()),
                           sondeo_antes=s0[h], sondeo_despues=s1[h])
    datos['B'] = dict(tasa_oliva_estimulada=float(np.mean(oliva)), lados=res)
    print(f"B · peso PF→Purkinje: derecho {res[list(lado)[0]]['w_antes']:.3f} → {res[list(lado)[0]]['w_despues']:.3f}, "
          f"izquierdo {res[list(lado)[1]]['w_antes']:.3f} → {res[list(lado)[1]]['w_despues']:.3f} | {time.time() - t0:.0f} s",
          flush=True)

    L += ['## B) Cerebelo: la fibra trepadora enseña', '',
          'Cada célula de Purkinje recibe miles de fibras paralelas (el «contexto») y una sola fibra trepadora de la '
          'oliva inferior (el «error»). Regla del modelo: una sinapsis paralela activa poco antes de que llegue la '
          'fibra trepadora se debilita (depresión a largo plazo); si no hay error, se recupera lentamente.', '',
          f'**Protocolo** ({n} ensayos): contexto X = núcleos pontinos izquierdos (fibras musgosas hacia Crus I y II '
          'del hemisferio cerebeloso **derecho**) emparejado con la oliva inferior izquierda (fibras trepadoras hacia '
          f'el mismo hemisferio; durante el emparejamiento la oliva dispara a {np.mean(oliva):.1f} Hz); contexto Y = '
          'núcleos pontinos derechos (hemisferio cerebeloso **izquierdo**) sin error. Las dos mitades del cerebelo '
          'hacen de experimento y de control en la misma simulación.', '',
          '| Hemisferio cerebeloso | Sinapsis paralela → Purkinje | Peso medio antes | Peso medio después | Cambio | '
          'Sinapsis deprimidas¹ | Sinapsis potenciadas¹ |', '|---|---:|---:|---:|---:|---:|---:|']
    for nombre, r in res.items():
        L.append(f"| {nombre} | {r['sinapsis']:,} | {r['w_antes']:.3f} | {r['w_despues']:.3f} | "
                 f"{pct(r['w_despues'], r['w_antes']):+.1f} % | {100 * r['deprimidas']:.1f} % | "
                 f"{100 * r['potenciadas']:.1f} % |".replace(',', '.'))
    L += ['', '¹ Sinapsis cuyo peso relativo cambió más de 0,05.', '',
          'Respuesta al contexto, con el aprendizaje congelado (reposo → durante el contexto, en Hz):', '',
          '| Hemisferio | Lectura | Antes | Después |', '|---|---|---|---|']
    for nombre, r in res.items():
        for k in r['sondeo_antes']:
            a, d = r['sondeo_antes'][k], r['sondeo_despues'][k]
            L.append(f'| {nombre} | {k} | {a[0]:.2f} → {a[1]:.2f} ({a[1] - a[0]:+.2f}) | '
                     f'{d[0]:.2f} → {d[1]:.2f} ({d[1] - d[0]:+.2f}) |')
    L.append('')


# =========================================================================== C) acetilcolina y noradrenalina
def parte_c(B, n, L, datos, t0):
    PRE = 'tal.mgn.*.TC ctx.a1.*.L4 ctx.a1.*.L23_IT ctx.a1.*.L5_IT'
    POST = 'ctx.a1.*.L4 ctx.a1.*.L23_IT ctx.a1.*.L5_IT ctx.a1.*.L5_ET'
    TONO = ['f05', 'f06', 'f07', 'f08']
    condiciones = OrderedDict([
        ('control', None),
        ('fisostigmina (más acetilcolina)', lambda c: c.farmaco('fisostigmina')),
        ('sin núcleo basal de Meynert (sin acetilcolina cortical)', lambda c: c.lesionar('prb.ch4.*.ACh', 1.0)),
        ('sin locus coeruleus (sin noradrenalina)', lambda c: c.lesionar('pon.lc.*.NA', 1.0)),
    ])
    c = B.c
    a1 = [c.q.c_idx[('a1', h)] for h in ('I', 'D')]

    def correr(antes, con_puerta):
        c = B.reponer(aprendizaje=True)
        if not con_puerta:                       # contrafactual: misma química, puerta anulada
            c.q.K_ACH, c.q.K_NA = 0.0, 0.0
        try:
            if antes:
                antes(c)
            c.congelar(estructura=True, aprendizaje=True, homeostasis=True)
            c.avanzar(T_ESTAB)
            c.congelar(estructura=True, aprendizaje=False, homeostasis=True)
            w0, _ = c.sinapsis_de(PRE, POST, regla='stdp')
            puerta, ach, na, tasa_pre, tasa_post = [], [], [], [], []
            for _ in range(n):
                for g in TONO:
                    c.estimular('ent.coclea.*.ganglio_espiral', grupo=g)
                m = c.medir(300)
                c.reposo()
                # química de A1 al acabar el tono: los tres valores se leen en el mismo instante
                puerta.append(float(c.q.puerta[a1].mean()))
                ach.append(c.q.nivel('ACh', 'a1'))
                na.append(c.q.nivel('NA', 'a1'))
                tasa_pre.append(m.tasa('tal.mgn.*.TC'))
                tasa_post.append(m.tasa('ctx.a1.*.L4 ctx.a1.*.L23_IT ctx.a1.*.L5_IT'))
                c.avanzar(300)
            w1, _ = c.sinapsis_de(PRE, POST, regla='stdp')
            d = w1 - w0
            return dict(sinapsis=int(d.size), ach=float(np.mean(ach)), na=float(np.mean(na)),
                        puerta=float(np.mean(puerta)), tasa_talamo=float(np.mean(tasa_pre)),
                        tasa_corteza=float(np.mean(tasa_post)), cambio_abs=float(np.abs(d).mean()),
                        cambio_neto=float(d.mean()))
        finally:
            if not con_puerta:
                del c.q.K_ACH, c.q.K_NA

    res = OrderedDict()
    for nombre, antes in condiciones.items():
        r = correr(antes, True)
        if antes:
            r['sin_puerta'] = correr(antes, False)
            r['efecto_puerta'] = r['cambio_abs'] / max(1e-12, r['sin_puerta']['cambio_abs'])
        res[nombre] = r
        print(f"C · {nombre}: puerta {r['puerta']:.2f}, |Δw| medio {1000 * r['cambio_abs']:.2f} milésimas"
              + (f", con la puerta anulada {1000 * r['sin_puerta']['cambio_abs']:.2f}" if antes else '')
              + f" | {time.time() - t0:.0f} s", flush=True)
    datos['C'] = res
    ref = res['control']
    L += ['## C) Acetilcolina y noradrenalina: la puerta de la plasticidad cortical', '',
          'La plasticidad hebbiana de la corteza (STDP) no es constante: en el modelo su velocidad se multiplica por '
          'una «puerta» que crece con la acetilcolina (atención) y la noradrenalina (alerta, novedad) de la región: '
          'puerta = 1 + 0,6·(ACh − 1) + 0,4·(NA − 1), acotada entre 0,25 y 3.', '',
          f'**Protocolo**: {n} tonos de 300 ms (bandas f05–f08, los dos oídos) y se mide cuánto cambian, sinapsis a '
          f'sinapsis, los {miles(ref["sinapsis"])} contactos con STDP del tálamo auditivo y de la corteza auditiva '
          'primaria. Como un fármaco o una lesión también cambian cuánto disparan las neuronas (y con ello '
          'la cantidad de STDP), cada condición se repite con la puerta anulada (misma química, misma actividad): el '
          'cociente entre ambas aísla el efecto de la puerta.', '',
          '| Condición | ACh en A1 | NA en A1 | Puerta | Tálamo auditivo (Hz) | Corteza auditiva (Hz) | Cambio medio '
          'por sinapsis (milésimas de w_max) | Igual, con la puerta anulada | Efecto de la puerta |',
          '|---|---:|---:|---:|---:|---:|---:|---:|---:|']
    for nombre, r in res.items():
        sp = f"{1000 * r['sin_puerta']['cambio_abs']:.2f} | ×{r['efecto_puerta']:.2f}" if 'sin_puerta' in r else '— | —'
        L.append(f"| {nombre} | {r['ach']:.2f} | {r['na']:.2f} | {r['puerta']:.2f} | {r['tasa_talamo']:.1f} | "
                 f"{r['tasa_corteza']:.1f} | {1000 * r['cambio_abs']:.2f} | {sp} |")
    L += ['', 'Acetilcolina, noradrenalina y puerta: los tres se leen en la corteza auditiva primaria en el mismo '
              'instante, al acabar cada tono, y se promedian (1 = nivel tónico). La puerta se calcula en cada '
              'hemisferio y en cada tono antes de promediar, y está acotada, así que no coincide al céntimo con la '
              'fórmula aplicada a las medias de la tabla.', '']


def secciones(texto):
    """Divide un informe en su cabecera y sus partes: {'': cabecera, 'A': ..., 'B': ..., 'C': ...}."""
    out, clave = OrderedDict([('', [])]), ''
    for linea in texto.split('\n'):
        if linea[:3] == '## ' and linea[4:5] == ')':
            clave = linea[3]
            out[clave] = []
        out[clave].append(linea)
    return OrderedDict((k, '\n'.join(v).rstrip('\n')) for k, v in out.items())


def fusionar(escala, texto, datos):
    """Si solo se repitieron algunas partes, las sustituye en el informe que ya existía y deja el resto."""
    ruta_md = os.path.join(RESULTADOS, f'aprendizaje_{escala:g}.md')
    ruta_json = os.path.join(RESULTADOS, f'aprendizaje_{escala:g}.json')
    if not (os.path.exists(ruta_md) and os.path.exists(ruta_json)):
        return texto, datos
    with open(ruta_md, encoding='utf-8') as f:
        viejo = secciones(f.read())
    with open(ruta_json, encoding='utf-8') as f:
        d = json.load(f, object_pairs_hook=OrderedDict)
    viejo.update((k, v) for k, v in secciones(texto).items() if k)
    d.update((k, v) for k, v in datos.items() if k in ('A', 'B', 'C'))
    orden = [''] + sorted(k for k in viejo if k)
    return '\n\n'.join(viejo[k] for k in orden) + '\n', d


def main():
    escala = argumentos(0.05)
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    partes = sys.argv[3] if len(sys.argv) > 3 else 'ABC'
    t0 = time.time()
    B = Banco(escala, aprendizaje=True)
    c = B.c
    datos = OrderedDict(escala=escala, ensayos=n)
    L = [f'# Aprendizaje biológico · escala {escala:g}', '',
         f'Red de {c.red.N:,} neuronas.'.replace(',', '.') + ' Cableado y homeostasis congelados para que lo único que '
         'cambie sean los pesos sinápticos; cada condición parte del mismo cerebro adulto. Las reglas son locales: '
         'ninguna sinapsis «conoce» el objetivo del experimento.', '']
    if 'A' in partes:
        parte_a(B, n, L, datos, t0)
    if 'B' in partes:
        parte_b(B, max(6, n), L, datos, t0)
    if 'C' in partes:
        parte_c(B, n, L, datos, t0)
    texto = '\n'.join(L)
    if partes != 'ABC':
        texto, datos = fusionar(escala, texto, datos)
    ruta = escribir(f'aprendizaje_{escala:g}.md', texto)
    guardar_json(f'aprendizaje_{escala:g}.json', datos)
    print(f'Informe: {ruta} | {time.time() - t0:.0f} s reales')


if __name__ == '__main__':
    main()
