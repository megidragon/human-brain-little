# -*- coding: utf-8 -*-
"""P113. ¿Aprende el cerebro a hacer solo lo que el maestro le ha hecho hacer, y lo conserva?

Lo juzga por lo que hace el cuerpo suelto (metros hacia delante y hacia la meta, bocados, segundos sentado), no solo por el
acierto: en el banco sin cerebro (p112) el acierto podía subir mientras el andar desaparecía.  Tampoco valen los metros en
total: unas piernas que tiemblan mecen el cuerpo adelante y atrás y suman 40 por minuto sin salir del sitio.

    PLANTILLA=datos/estado_p40_X_e0.1 CEREBRO_GUIA="..." ESCALA=0.1 DISPOSITIVO=gpu \\
        python p113_aprende.py SALIDA leccion=andar minutos=4 [alfa=1] [etapas=1,2,4] [control=1] [evals=2] [seg=30]
                               [pausa=mirar:5] [recarga=1] [semilla=1] [leccion2=comer] [premio=no]

En cada etapa apunta también lo que han cambiado los pesos:
- de cada microzona (músculo y lado): peso medio de sus fibras paralelas, su dispersión, cuántas están en un tope, cuánto se
  han apartado del de nacer y cuánto se parece ese cambio al de la etapa anterior (1: el mismo aprendizaje, asentado);
- de cada vía plástica del cerebro que cambia, el peso medio en proporción al máximo.
Todo va a datos/SALIDA.json (una entrada por etapa) y se resume al acabar.

Si el genoma tiene generador de pasos, mide también la zancada: el primer armónico de caderas, rodillas y tobillos según la fase
del generador, comparado con el del maestro (llevado, antes de empezar).  «zancada» 1: la misma forma, la misma amplitud y a
tiempo; 0: nada; «a destiempo»: cuántos grados va adelantada o atrasada.  El movimiento de cada tic queda en datos/SALIDA_traza.npz.

alfa=        cuánto lleva el maestro el cuerpo mientras se practica (1: del todo; 0,3: acompaña).
alfas= sigues= etas=   lo mismo que alfa, sigue y eta, con un valor por etapa (el último se repite): «alfas=1,0.5,0.3» retira la guía.
ayuda=U:E:L  el maestro deja intentar y solo lleva el cuerpo, L segundos, cuando el alumno pasa E segundos a más de U de lo que le pide
             (sesion.Ayuda); los primeros `empieza` minutos (1), según «alfas».
sigue=K      el maestro acompasa su paso al del generador del cerebro: en cada relevo corrige K veces lo que se han separado.
vias=O>D:F,...  multiplica por F, antes de empezar, las sinapsis de las vías que van de O a D (por el principio de sus nombres).
golgi=F      multiplica por F la ganancia del control de cada capa de granulosas (la opción «golgi» del genoma; simulador._golgi_paso).
plazo=MS     cuánto antes del error estaba lo que hay que corregir (cambia_plazo; por omisión, el del genoma: 80).  Lo que tarda, en p124.
control=1    las fibras paralelas de las microzonas no cambian: lo que gane es costumbre, reflejo u otra vía.
leccion2     otra lección que se practica después: ¿se lleva por delante la primera?
pausa=       lo que hace después por su cuenta (α = 0), aprendiendo: «mirar:5», cinco minutos sin practicar; «pasos:5», practicando solo.
reposo=S     tras cada etapa, S segundos de descanso (mira a su alrededor, con el aprendizaje en marcha) y otro examen: lo que queda de
             lo practicado cuando la memoria rápida se ha apagado.
media=M      examina además con la media de los pesos en los últimos M minutos de práctica: lo que guardaría una memoria más lenta.
kguia=K      lo deprisa que lleva el cuerpo el maestro: la parte de lo que falta que recorre en cada tic (sesion.K_GUIA, 0,39).
cerca=Q      en «recoger» y «pasar», el maestro sin guion (lecciones.Recoger.CERCA_Q).
CEREBRO_CUERPO="ganancia=7,largo=0.6"   músculos cuya fuerza depende de su longitud (cuerpo.Esqueleto.LARGO).
compas=1     el compás del maestro lo lleva la sesión (Compas, como en la escuela) y no Zancada; hacen lo mismo.
CEREBRO_MEMORIA="tau_cons_cb_s=120,tau_vuelta_cb_s=60"   la memoria de dos velocidades del cerebelo, la del motor (simulador.activar_memoria).
recarga=1    al final guarda el cerebro, lo carga de nuevo y vuelve a medir.
"""
import json
import math
import os
import sys
import time

import numpy as np

from p38_imitacion import DATOS, preparar

from cerebro import nucleo as nk                                # noqa: E402
from cerebro.genoma.aprendizaje import CABEZA, ORDEN            # noqa: E402
from entrenamiento.cinematica import CADERA, RODILLA, TOBILLO   # noqa: E402
from entrenamiento.lecciones import LECCIONES                   # noqa: E402
from entrenamiento import sesion                               # noqa: E402
from entrenamiento.sesion import Ayuda, Sesion                  # noqa: E402

CLAVE = dict(andar='adelante_por_minuto', pasos='adelante_por_minuto', comer='bocados_por_minuto', ir_a_comida='bocados', buscar='bocados', descansar='sentado_s',
             mirar='mirando', dormir='tumbado_s', volver_a_casa='distancia_final', recoger='movidos_por_minuto', pasar='movidos_por_minuto', llevar='movidos_por_minuto')
HZ = {'M1': 'ctx.m1.*.L5_ET', 'oliva': 'bul.oliva.*.zonas', 'Purkinje': 'cbl.zonas.*.purkinje', 'núcleo': 'cbl.zonas.*.nucleo',
      'rojo': 'mes.rojo.*.zonas', 'premotoras': 'med.premotora.*.glu', 'motoneuronas': 'sal.medular.*.motoneuronas'}


def escala_vias(c, texto):
    """«origen>destino:factor,...»: cambia el peso de unas vías en un cerebro ya desarrollado."""
    r = c.red
    if not texto:
        return
    c.al_dia('syn_w')
    for x in texto.split(','):
        via, f = x.rsplit(':', 1)
        o, d = via.split('>')
        n = 0
        for q, pr in enumerate(r.proys):
            if pr.origen.startswith(o) and pr.destino.startswith(d):
                a = int(r.pr_off[q])
                r.syn_w[a:a + int(r.pr_K[q]) * int(r.pop_n[r.pr_src[q]])] *= float(f)
                n += 1
        print(f'   {via} x {f} ({n} proyecciones)')
    c.a_la_tarjeta('syn_w')


def cambia_plazo(c, texto):
    """«plazo=250»: lo que espera cada espiga de la fibra paralela antes de mirar si llegó la trepadora (ms), en las
    microzonas de un cerebro ya desarrollado (la opción «plz» del genoma)."""
    if not texto:
        return
    r, L = c.red, c.red.PRO[9]
    for q, pr in enumerate(r.proys):
        if pr.regla.startswith('cerebelo') and ('.zonas.' in pr.destino or 'cbl.cabeza.' in pr.destino):
            L[q] = int(texto)
    if int((c.red.PRO[7] + L).max()) >= r.r_anillo:
        raise SystemExit(f'el anillo de espigas solo guarda {r.r_anillo} ms')
    if c.gpu is not None:                                       # la tarjeta tiene su copia: en la lista de tareas y en la de proyecciones
        g = c.gpu
        T, P = g.d_TAREA.copy_to_host(stream=g.flujo), g.d_PROI.copy_to_host(stream=g.flujo)
        g.flujo.synchronize()
        T[7] = np.where(T[1] == 1, c.red.PRO[7][T[0]] + L[T[0]], T[7])
        P[9, :len(L)] = L
        g.d_TAREA.copy_to_device(T, stream=g.flujo)             # encima de la suya: el motor guarda la referencia
        g.d_PROI.copy_to_device(P, stream=g.flujo)
        g.flujo.synchronize()
    print(f'   plazo de las microzonas: {texto} ms')


class Zonas:
    """Los pesos de las fibras paralelas de cada microzona."""

    def __init__(self, c):
        self.c, r = c, c.red
        self.nombres = [f'{h}.{m}' for h in 'ID' for m in ORDEN]
        if 'cbl.cabeza.I.purkinje' in r.idx:             # las de la boca y el cuello (opción «cabz»)
            self.nombres += [f'{h}.{m}' for h in 'ID' for m in CABEZA]
        self.nz = len(self.nombres)
        c.al_dia('syn_tgt', 'syn_cnt', 'syn_w')
        self.proy = [q for q, pr in enumerate(r.proys) if ('.zonas.' in pr.destino or 'cbl.cabeza.' in pr.destino) and pr.regla.startswith('cerebelo')]
        de = np.full(r.n_din, -1, np.int64)
        for i, n in enumerate(self.nombres):
            h, m = n.split('.')
            a, b = r.rango(f"cbl.{'cabeza' if m in CABEZA else 'zonas'}.{h}.purkinje", m)
            de[a:b] = i
        sin, zona, tope = [], [], []
        for q in self.proy:
            n, K = int(r.pop_n[r.pr_src[q]]), int(r.pr_K[q])
            cnt = r.syn_cnt[r.pr_coff[q]:r.pr_coff[q] + n].astype(np.int64)
            k = np.nonzero((np.arange(K)[None, :] < cnt[:, None]).ravel())[0] + int(r.pr_off[q])
            sin.append(k)
            zona.append(de[r.syn_tgt[k]])
            tope.append(np.full(k.size, r.pr_wmax[q], np.float32))
        self.sin, self.zona, self.tope = np.concatenate(sin), np.concatenate(zona), np.concatenate(tope)
        self.n = np.bincount(self.zona, minlength=self.nz)
        self.w0 = r.syn_w[self.sin] / self.tope
        self.antes = None

    def lee(self):
        self.c.al_dia('syn_w')
        return self.c.red.syn_w[self.sin] / self.tope

    def pon(self, w):
        self.c.al_dia('syn_w')
        self.c.red.syn_w[self.sin] = np.clip(w, 0.0, 1.0) * self.tope
        self.c.a_la_tarjeta('syn_w')

    def media(self, x):
        return np.bincount(self.zona, x, minlength=self.nz) / self.n

    def mira(self):
        self.c.al_dia('syn_w')
        w = self.c.red.syn_w[self.sin] / self.tope
        d = w - self.w0
        out = dict(peso=self.media(w), dispersion=np.sqrt(np.maximum(self.media(w ** 2) - self.media(w) ** 2, 0)),
                   en_cero=self.media(w < 0.03), en_tope=self.media(w > 0.97), cambio=np.sqrt(self.media(d ** 2)))
        if self.antes is not None:
            a = self.antes
            na, nb = np.sqrt(self.media(a ** 2)), np.sqrt(self.media(d ** 2))
            out['parecido'] = self.media(a * d) / np.maximum(na * nb, 1e-9)
        self.antes = d
        return {k: np.round(v, 4).tolist() for k, v in out.items()}


def vias(c):
    """Peso medio, en proporción al máximo, de cada vía plástica del cerebro."""
    r = c.red
    c.al_dia('syn_w', 'syn_cnt')
    suma, n = np.zeros(r.n_proy), np.zeros(r.n_proy, np.int64)
    nk.estadistica_pesos(r.pop_n, r.PRO, r.SIN, suma, n)
    return {f'{pr.origen}>{pr.destino}': round(float(suma[q] / max(n[q], 1) / max(r.pr_wmax[q], 1e-9)), 5)
            for q, pr in enumerate(r.proys) if pr.regla != 'fija' and n[q] > 0}


def acercarse(lec):
    """Metros por minuto que el cuerpo gana hacia donde mira el maestro."""
    e = dict(meta=None, d=0.0, gana=0.0, n=0)
    tic0 = lec.tic

    def tic(accion, andado):
        tic0(accion, andado)
        e['n'] += 1
        if lec.maestro.mirada is not None:
            p = np.asarray(lec.maestro.mirada(), float)
            d = math.hypot(p[0] - lec.m.pos[0], p[2] - lec.m.pos[2])
            if e['meta'] is not None and np.abs(e['meta'] - p).max() < 0.3:
                e['gana'] += e['d'] - d
            e['meta'], e['d'] = p, d
    lec.tic = tic
    return e


class Zancada:
    """Las piernas en cada tic, y la fase del generador de pasos de la médula."""
    CENTROS = [(h, g) for h in 'ID' for g in ('flexor', 'extensor')]

    def __init__(self, s):
        self.s, self.c, self.filas, self.maestro, self.todo = s, s.cu.c, [], None, {}
        self.hay = 'med.marcha.I.centro' in self.c.red.nombres
        self.lec, self.sigue, self.x, self.relevo = None, 0.0, 0.0, 0.42   # relevo: fase del maestro cuando el flexor izquierdo toma el relevo
        intencion = s._intencion

        def tras(accion):
            intencion(accion)
            hz = [0.0] * 4
            if self.hay:
                self.c.al_dia('cuenta')
                n = [int(self.c.red.cuenta[slice(*self.c.red.rango(f'med.marcha.{h}.centro', g))].sum()) for h, g in self.CENTROS]
                hz = [a - b for a, b in zip(n, self.antes)] if self.filas else hz
                self.antes = n
                if self.sigue and self.lec is not None:
                    x = self.x + 0.5 * ((hz[0] - hz[1]) - (hz[2] - hz[3]) - self.x)
                    if self.x < 0 <= x:
                        d = (self.relevo - self.lec.maestro.fase + 0.5) % 1.0 - 0.5
                        self.lec.maestro.fase = (self.lec.maestro.fase + self.sigue * d) % 1.0
                    self.x = x
            self.filas.append(np.concatenate([s.qc.ravel(), np.asarray(s._g_q, float).ravel(), hz]))
        s._intencion = tras

    @staticmethod
    def fase(R):
        """Fase (0-1) en cada tic: 0, cuando el flexor izquierdo toma el relevo.  nan antes del primer paso y tras el último."""
        x = np.convolve((R[:, 0] - R[:, 1]) - (R[:, 2] - R[:, 3]), [0.25, 0.5, 0.25], 'same')
        k = np.nonzero((x[:-1] < 0) & (x[1:] >= 0))[0]
        cruces = k + x[k] / (x[k] - x[k + 1])
        f = np.full(len(x), np.nan)
        for a, b in zip(cruces[:-1], cruces[1:]):
            t = np.arange(int(np.ceil(a)), int(np.floor(b)) + 1)
            f[t] = (t - a) / (b - a)
        return f

    def armonico(self, F, desde=0):
        """Primer armónico de las seis articulaciones de las piernas."""
        f, Q = self.fase(F[:, -4:]), F[:, desde:desde + 20].reshape(-1, 2, 10)[:, :, [CADERA, RODILLA, TOBILLO]].reshape(-1, 6)
        ok = np.isfinite(f) & np.isfinite(Q).all(1)
        return 2.0 * (Q[ok] * np.exp(-2j * np.pi * f[ok])[:, None]).mean(0) if ok.sum() > 20 else np.zeros(6, complex)

    def cierra(self, nombre, llevado=False):
        F = np.array(self.filas)
        self.todo[nombre] = F.astype(np.float32)
        self.filas = []
        if not self.hay:
            return None
        if llevado:
            self.maestro = self.armonico(F, 20)
            return self.maestro
        q, m = self.armonico(F), self.maestro
        p = (np.conj(m) * q).sum() / max((np.abs(m) ** 2).sum(), 1e-9)
        return dict(zancada=round(float(p.real), 3), destiempo=round(float(np.degrees(np.angle(p)))), amplitud=round(float(abs(p)), 3),
                    resto=round(float(np.sqrt((np.abs(q - p * m) ** 2).sum() / max((np.abs(m) ** 2).sum(), 1e-9))), 3))


def compacta(registro):
    """Lo que se guarda: de las vías, las 400 que más cambian desde la primera etapa, con un valor por etapa."""
    et = registro['etapas']
    if not et or 'vias' not in et[0]:
        return registro
    quedan = {k: [e['vias'].get(k) for e in et] for k in et[0]['vias']}
    cambian = {k: v for k, v in quedan.items() if max(abs(x - v[0]) for x in v if x is not None) > 0.02 * max(abs(v[0]), 1e-6)}
    return dict(registro, etapas=[{k: v for k, v in e.items() if k != 'vias'} for e in et],
                vias_que_cambian=dict(sorted(cambian.items(), key=lambda kv: -abs(kv[1][-1] - kv[1][0]))[:400]),
                vias=len(quedan), vias_que_cambian_un_2_por_ciento=len(cambian))


def main(salida, op):
    cu, s = preparar('')
    c = cu.c
    escala_vias(c, op.get('vias'))
    c._golgi = c._golgi * float(op.get('golgi', 1))
    cambia_plazo(c, op.get('plazo'))
    if op.get('kguia'):
        sesion.K_GUIA = float(op['kguia'])
    s.rng = np.random.default_rng(int(op.get('semilla', 1)) * 101)
    nombre, minutos, alfa = op.get('leccion', 'andar'), float(op.get('minutos', 4)), float(op.get('alfa', 1))
    evals, seg = int(op.get('evals', 2)), float(op.get('seg', 30))
    LECCIONES['recoger'].CERCA_Q = float(op.get('cerca', LECCIONES['recoger'].CERCA_Q))        # y «pasar», que lo hereda
    etapas = [float(x) for x in op.get('etapas', '1,2,4').split(',')]
    z = Zonas(c)
    control = op.get('control') == '1'
    if control:
        c.red.pr_eta0[z.proy] = 0.0
        c.red.pr_eta[z.proy] = 0.0
    elif op.get('eta'):
        c.red.pr_eta0[z.proy] = float(op['eta'])
    premiar = op.get('premio', 'no') != 'no'
    zan = Zancada(s)
    s.sigue = 0.0                                              # aquí el compás lo toma Zancada, con «sigue» y «sigues»
    zan.relevo = float(op.get('relevo', zan.relevo))
    lec = LECCIONES[nombre](s.m, np.random.default_rng(999))
    lec.duracion_s = 10.0
    s.episodio(lec, 1.0, entrenar=False)                       # la zancada del maestro, según la fase del generador
    zan.cierra('maestro', llevado=True)
    registro = dict(opciones=op, plantilla=os.environ.get('PLANTILLA', ''), guia=os.environ.get('CEREBRO_GUIA', ''),
                    memoria=os.environ.get('CEREBRO_MEMORIA', ''), cuerpo=os.environ.get('CEREBRO_CUERPO', ''), zonas=z.nombres, etapas=[])
    t0 = time.time()
    clave = CLAVE[nombre]

    def mide(etapa, min_practica, s=s, z=z):
        fila, hz0 = dict(etapa=etapa, minutos=min_practica, reloj_s=round(s.cu.c.t / 1000.0, 1)), {}
        rr, zan.filas = [], []                                 # la zancada, solo la del examen
        for ep in range(evals):
            lec = LECCIONES[nombre](s.m, np.random.default_rng(1000 + ep))
            lec.duracion_s = seg
            e = acercarse(lec)
            cc = s.cu.c
            cc.al_dia('cuenta')
            c0, t = cc.red.cuenta.copy(), cc.t
            r = s.episodio(lec, 0.0, entrenar=False)
            cc.al_dia('cuenta')
            for k, p in HZ.items():
                ids = np.concatenate([np.arange(*cc.red.rango(cc.red.nombres[i])) for i in cc.ids(p)])
                hz0.setdefault(k, []).append(float((cc.red.cuenta[ids] - c0[ids]).mean() / ((cc.t - t) * 1e-3)))
            rr.append(dict(acierto=r['acierto'], parte=r['parte'], hecho=r.get(clave), hacia_la_meta=60.0 * e['gana'] / max(e['n'] * 0.05, 1e-9),
                           **{k: r[k] for k in ('agarres', 'sostenido_s') if k in r}))
        fila['episodios'] = rr
        if s is zan.s:
            fila['zancada'] = zan.cierra(etapa)
            np.savez_compressed(os.path.join(DATOS, salida + '_traza.npz'), **zan.todo)
        fila['tasas'] = {k: round(float(np.mean(v)), 2) for k, v in hz0.items()}
        fila['microzonas'], fila['vias'] = z.mira(), vias(s.cu.c)
        if control and max(fila['microzonas']['cambio']) > 0:
            raise SystemExit('esto no es un control: las fibras paralelas de las microzonas han cambiado')
        registro['etapas'].append(fila)
        m = lambda k: np.mean([x[k] for x in rr if x[k] is not None])
        mz = fila['microzonas']
        print(f"{etapa:<26} {clave} {m('hecho'):7.2f} ({' '.join(f'{x['hecho']:.1f}' for x in rr)})" + (f"  agarres {m('agarres') * 60 / seg:.1f}" if 'agarres' in rr[0] else '') + f"  hacia la meta {m('hacia_la_meta'):+6.2f}  acierto {m('acierto'):.3f}"
              f"  parte {m('parte'):+.3f}"
              + (f"  zancada {fila['zancada']['zancada']:+.2f} (a destiempo {fila['zancada']['destiempo']:+d}°, amplitud {fila['zancada']['amplitud']:.2f}, resto {fila['zancada']['resto']:.2f})"
                 if fila.get('zancada') else '') +
              f" | cambio {np.mean(mz['cambio']):.3f}  tope {np.mean(mz['en_cero']):.2f}/{np.mean(mz['en_tope']):.2f}"
              f"  parecido {np.mean(mz.get('parecido', [np.nan])):.2f} | " + ' '.join(f'{k} {v:.1f}' for k, v in fila['tasas'].items()) + f'  ({time.time() - t0:.0f} s)', flush=True)
        with open(os.path.join(DATOS, salida + '.json'), 'w', encoding='utf-8') as f:
            json.dump(compacta(registro), f, ensure_ascii=False)

    # «media»: además de los pesos del momento, la media de los pesos en los últimos «media» minutos de práctica (exponencial; una
    # muestra cada 10 s).  Se examina aparte: si lleva mejor el paso, a lo aprendido le falta una memoria más lenta
    lenta = dict(w=0.0, n=0.0, tau=60.0 * float(op.get('media', 0)))

    ayuda = Ayuda(*(float(x) for x in op['ayuda'].split(':'))) if op.get('ayuda') else None
    empieza = [60.0 * float(op.get('empieza', 1))]

    def practica(otra, mins, a, premio, trozo=10.0 if op.get('media') else 30.0):
        hecho = 0.0
        while hecho < mins * 60.0 - 1e-6:
            lec = LECCIONES[otra](s.m, s.rng)
            lec.duracion_s = min(trozo, mins * 60.0 - hecho) if otra != 'dormir' else mins * 60.0
            zan.lec, zan.sigue = lec, float(op.get('sigue', 0))
            if op.get('compas') == '1':                        # que lo tome la sesión, como en la escuela
                zan.sigue, s.sigue = 0.0, zan.sigue
            r = s.episodio(lec, a, entrenar=True, premiar=premio, ayuda=ayuda if a > 0 and empieza[0] <= 0 else None)
            empieza[0] -= r['segundos']
            zan.lec = None
            hecho += r['segundos']
            if lenta['tau']:
                f = 1.0 - math.exp(-r['segundos'] / lenta['tau'])
                lenta['w'], lenta['n'] = lenta['w'] + f * (z.lee() - z.w0 - lenta['w']), lenta['n'] + f * (1.0 - lenta['n'])
        return r

    print(f"{salida}: {'CONTROL, ' if op.get('control') == '1' else ''}{nombre}, α {alfa:g}, {os.environ.get('PLANTILLA', '')}", flush=True)
    mide('antes', 0.0)
    hecho = 0.0
    lista = lambda k, otro: [float(x) for x in op[k].split(',')] if k in op else [otro]
    alfas, sigues, etas = lista('alfas', alfa), lista('sigues', float(op.get('sigue', 0))), lista('etas', None)
    for i, e in enumerate([x for x in etapas if x <= minutos + 1e-9]):
        op['sigue'] = sigues[min(i, len(sigues) - 1)]
        if etas[0] is not None and not control:
            c.red.pr_eta0[z.proy] = etas[min(i, len(etas) - 1)]
        r = practica(nombre, e - hecho, alfas[min(i, len(alfas) - 1)], premiar)
        hecho = e
        print(f"   guiado: acierto {r['acierto']:.3f}, {clave} {r.get(clave)}, llevado el {r['alfa']:.0%}", flush=True)
        mide(f'tras {e:g} min', e)
        if lenta['tau']:
            w = z.lee()
            z.pon(z.w0 + lenta['w'] / lenta['n'])
            mide(f'  la media, a los {e:g}', e)
            z.pon(w)
        if op.get('reposo'):
            practica('mirar', float(op['reposo']) / 60.0, 0.0, False)
            mide(f'  y {op["reposo"]} s de reposo', e)
    if op.get('leccion2'):
        otra, mins = op['leccion2'].split(':')
        practica(otra, float(mins), alfa, premiar)
        mide(f'tras {mins} min de {otra}', hecho)
    for tramo in filter(None, op.get('pausa', '').split(',')):
        otra, mins = tramo.split(':')
        practica(otra, float(mins), 0.0, False)
        mide(f'pausa: {mins} min {otra}', hecho)
    if op.get('recarga') == '1':
        import shutil
        from cerebro.interfaz.__main__ import cerebro_adulto
        from entrenamiento.__main__ import _cuerpo
        from entrenamiento.mundo import Mundo
        carpeta = os.path.join(DATOS, f'estado_{salida}')
        shutil.rmtree(carpeta, ignore_errors=True)
        cu.guardar(carpeta)
        w0, antes = z.w0, z.antes
        cu2 = _cuerpo(cerebro_adulto(carpeta=carpeta, dispositivo=os.environ.get('DISPOSITIVO', 'gpu')))
        cu2.cargar(carpeta, cerebro=False)
        cu2.c.q.plast = 2.0
        s2 = Sesion(cu2, Mundo(1), np.random.default_rng(38), premio='dulce')
        z2 = Zonas(cu2.c)                                       # las mismas sinapsis que se miraban: la poda puede haber quitado alguna
        z2.sin, z2.zona, z2.tope, z2.n, z2.w0, z2.antes = z.sin, z.zona, z.tope, z.n, w0, antes
        mide('guardado y vuelto a cargar', hecho, s2, z2)


if __name__ == '__main__':
    main(sys.argv[1], dict(a.split('=', 1) for a in sys.argv[2:]))
