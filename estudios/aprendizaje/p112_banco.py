# -*- coding: utf-8 -*-
"""P112. Banco sin cerebro: ¿qué le hace falta a una microzona del cerebelo para aprender un movimiento del maestro?

El cuerpo, el mundo, el maestro y las lecciones son los de verdad.  El cerebro entero se cambia por lo que hay en el
circuito de las microzonas, a tasas:
  musgosas    los husos de los 40 músculos (reposo 10 Hz, hasta 40; `husos` neuronas por músculo, con ruido de Poisson) y
              la copia de la orden que baja a cada músculo; y lo que se le quiera contar de la situación (`contexto`)
  granulosas  cada una junta 4 musgosas al azar y dispara por encima de un umbral, a `hzg` Hz de media
  Purkinje    una por músculo: suma sus fibras paralelas; lo que baja de su tasa de siempre sube la orden del músculo,
              como mucho `mando` Hz (lo medido en el genoma adoptado: 1,2 Hz)
  trepadora   0,5 Hz en reposo y hasta 12 con lo que al músculo le falta por contraerse (lo medido en p111)
Reglas:
  actual      w += eta * (alfa * (1 - w) - tr * w)      la del motor: cada peso acaba en alfa / (alfa + tr)
  suma        w += eta * (alfa - tr)                    la depresión y la potenciación no dependen del peso: solo se
              queda quieta cuando la trepadora dispara a su reposo, es decir, cuando ya no hay error
  blanda      w += eta * (alfa * (1 - w)^mu - tr * w^mu)   entre las dos (mu = 1, la actual; mu = 0, la suma)
  signo       w -= eta * (tr - tr del antagonista)      cada microzona aprende también del error contrario: la trepadora del
              antagonista, por las interneuronas, potencia lo que la propia deprime.  Sin error no hay sesgo ninguno
Con fase_viva=1 el maestro sigue el paso del cuerpo: pide lo que toca según cómo están las piernas, no según su reloj.
Con hio=1 la oliva ajusta su excitabilidad para disparar a 1 Hz de media, como la del motor (homeostasis intrínseca de un
minuto): es el equilibrio de Kenyon, Medina y Mauk (1998), en el que potenciación y depresión se compensan.

    python p112_banco.py [leccion=andar] [regla=suma] [mando=8] [husos=10] [hzg=3] [minutos=10] [alfa=auto] [semilla=1]
"""
import math
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from cerebro.interfaz.cuerpo import Esqueleto                    # noqa: E402
from entrenamiento.cinematica import CADERA                      # noqa: E402
from entrenamiento.lecciones import LECCIONES                    # noqa: E402
from entrenamiento.mundo import TIC_S, Mundo                     # noqa: E402
from entrenamiento.sesion import K_GUIA, LADOS                   # noqa: E402

DT = TIC_S
NZ = 40                                                          # lado * 20 + segmento * 2 + (0 flexor, 1 extensor)


def marcar_el_paso(mae):
    """El maestro sigue el paso del cuerpo: antes de cada tic de la marcha pone su fase en la del cuerpo, la que más se
    parece por la postura y la velocidad de las piernas.  Lo que pide es lo que toca en ese momento, vaya quien vaya
    delante."""
    from entrenamiento.cinematica import CADERA, RODILLA, TOBILLO
    from entrenamiento.maestro import T_PASO, X_PASO
    seg = (CADERA, RODILLA, TOBILLO)
    n, original = 64, mae.piernas_andar
    f0, T = mae.fase, np.zeros((n, 2, 3))
    for i in range(n):                                            # la plantilla del paso recto, por fases
        class G:
            q = np.zeros((2, 10))
        mae.fase = i / n - DT / T_PASO
        original(G, 0.0, X_PASO)
        T[i] = G.q[:, seg]
    mae.fase = f0
    V = (np.roll(T, -1, 0) - np.roll(T, 1, 0)) * n / (2 * T_PASO)
    esc = T.std(0) + 0.02
    escv = V.std(0) + 0.1
    antes = [None]

    def piernas(g, giro=0.0, x=X_PASO):
        q = mae.m.cin.q[:, seg].copy()
        if antes[0] is not None:
            v = (q - antes[0]) / DT
            c = (((T - q) / esc) ** 2).sum((1, 2)) + 0.5 * (((V - v) / escv) ** 2).sum((1, 2))
            # y que no salte: cuesta apartarse de la fase que llevaba
            d = (np.arange(n) / n - mae.fase + 0.5) % 1.0 - 0.5
            c += 6.0 * (d / 0.15) ** 2
            i = int(np.argmin(c))
            mae.fase = (mae.fase + 0.5 * ((i / n - mae.fase + 0.5) % 1.0 - 0.5)) % 1.0
        antes[0] = q
        original(g, giro, x)
    mae.piernas_andar = piernas


class Banco:
    def __init__(self, op):
        g = lambda k, v: type(v)(op.get(k, v))
        self.regla, self.mando = g('regla', 'suma'), g('mando', 8.0)
        self.husos, self.hzg, self.N = g('husos', 10), g('hzg', 3.0), g('n', 3000)
        self.eta, self.base_cf, self.topeP = g('eta', 0.02), g('base_cf', 0.5), g('tope', 1.0)
        self.retraso, self.ruido = g('retraso', 2), g('ruido', 1.0)
        self.copia, self.contexto = g('copia', 1), g('contexto', 0)
        self.umbral = g('umbral', 0.5)                           # parte del tiempo que cada granulosa calla
        self.reflejo = g('reflejo', 1.5)                         # Hz del reflejo del tendón con carga plena
        self.reciproca, self.fase_viva = g('reciproca', 0.5), g('fase_viva', 0)
        self.hio, self.mu_w, self.alfa_cb = g('hio', 0), g('mu', 0.3), g('alfa_cb', 0.0)
        self.b_io, self.r_io = np.zeros(NZ), np.full(NZ, 1.0)
        self.sem = g('semilla', 1)
        self.rng = np.random.default_rng(self.sem)
        r = np.random.default_rng(100 + self.sem)
        # generador de pasos de la médula: una fase que corre sola (periodo T0) y que el movimiento de las caderas arrastra
        # (kapa, en Hz).  Al cerebelo le llega una copia: los cuatro medios centros, flexor y extensor de cada pierna
        self.cpg, self.pcpg, self.kapa, self.T0 = g('cpg', 0), g('pcpg', 0.25), g('kapa', 1.5), g('T0', 0.9)
        self.fase, self.marcha, self.qh, self.lento = 0.0, 0.0, None, np.zeros(2)
        self.nm = NZ + (NZ if self.copia else 0) + 4 + 4
        # cada granulosa de un lado: 4 musgosas; tres de cada cuatro, de su lado del cuerpo
        self.con = np.zeros((2, self.N, 4), np.int64)
        for l in (0, 1):
            lado = np.where(r.random((self.N, 4)) < 0.75, l, 1 - l)
            m = r.integers(0, 20, (self.N, 4)) + 20 * lado
            if self.copia:
                m = m + NZ * (r.random((self.N, 4)) < 0.3)
            if self.contexto:
                c = r.random((self.N, 4)) < 0.1
                m = np.where(c, self.nm - 8 + r.integers(0, 4, (self.N, 4)), m)
            if self.cpg:
                c = r.random((self.N, 4)) < self.pcpg
                m = np.where(c, self.nm - 4 + r.integers(0, 4, (self.N, 4)), m)
            self.con[l] = m
        self.W = np.full((2, 20, self.N), 0.5, np.float32)
        self.mu = np.full((2, self.N), 0.8)                       # suma media de las 4 entradas (se ajusta sola: Golgi)
        self.des = np.full((2, self.N), 0.2)
        self.esq = Esqueleto()
        self.m = Mundo(1)
        self.orden = np.zeros(NZ)
        self.filtro = np.zeros(NZ)
        self.rr = np.zeros(NZ)
        self.hist = [np.zeros((2, self.N), np.float32)] * 8
        self.refl = np.zeros(NZ)
        self.y = np.zeros(NZ)

    def generador(self, q):
        """La copia de los cuatro medios centros (0-1), y un tic de su fase.  Las caderas la arrastran: una cadera que se
        estira adelanta la flexión, como en los pasos del recién nacido (Pang y Yang 2000)."""
        s = (q[0, CADERA] - q[1, CADERA]) / 0.5
        v = 0.0 if self.qh is None else (s - self.qh) / DT
        self.qh = s
        z = complex(s, -v * self.T0 / (2 * math.pi))
        R = min(1.0, abs(z))
        dif = np.angle(z * np.exp(-2j * math.pi * self.fase)) if R > 1e-6 else 0.0
        self.fase = (self.fase + DT * (1.0 / self.T0 + self.kapa * R * math.sin(dif))) % 1.0
        c = 2 * math.pi * self.fase
        # pierna izquierda: apoya (extensor) de 0 a 0,5 y va por el aire (flexor) de 0,5 a 1; la derecha, al revés.  Cada
        # medio centro con su sitio en el ciclo: dos de cada pierna, a un cuarto de vuelta
        if self.cpg == 1:
            r = np.maximum(np.array([math.cos(c), math.sin(c), -math.cos(c), -math.sin(c)]), 0.0)
        else:                                 # como en la médula del genoma: cada medio centro solo está encendido o apagado
            e = 1.0 if self.fase < 0.5 else 0.0
            self.lento += (np.array([e, 1.0 - e]) - self.lento) * (1.0 - math.exp(-DT / 0.15))
            r = np.array([e, 1.0 - e, e, 1.0 - e]) if self.cpg == 2 else np.array([e, 1.0 - e, self.lento[0], self.lento[1]])
        r = r * self.marcha                   # cpg=3: además, una copia lenta (150 ms) de cada uno
        return self.rng.poisson(40.0 * r * DT * 40) / (DT * 40) / 40.0

    def cerebelo(self, q, w, ctx, aprende, cf):
        """un tic: (posición, velocidad)[2, 10] de lo que siente el cuerpo -> orden (Hz) de cada músculo"""
        rng = self.rng
        s = np.empty((2, 10, 2))
        s[..., 0] = -q + 0.3 * np.maximum(-w, 0.0)
        s[..., 1] = q + 0.3 * np.maximum(w, 0.0)
        s = np.clip(s.reshape(NZ), -1, 1)
        hz = np.where(s >= 0, 10 + 30 * s, 10 * (1 + s))
        x = np.zeros(self.nm)
        x[:NZ] = rng.poisson(hz * DT * self.husos) / (DT * self.husos) / 40.0
        if self.copia:
            c = 5.0 + np.clip(self.orden, -5, 35)
            x[NZ:2 * NZ] = rng.poisson(c * DT * self.husos) / (DT * self.husos) / 40.0
        x[-8:-4] = ctx
        if self.cpg:
            x[-4:] = self.generador(q)
        e = x[self.con].sum(-1)
        if aprende is not None:
            self.mu += (e - self.mu) * DT / 20.0
            self.des += (np.abs(e - self.mu) - self.des) * DT / 20.0
        # umbral: su media; con reparto normal calla la mitad del tiempo.  La media de (e - mu)+ es 0,5 veces la desviación
        a = np.maximum(e - self.mu, 0.0) / (0.5 * self.des + 1e-3) * self.hzg
        n = rng.poisson(np.minimum(a, 60.0) * DT).astype(np.float32)
        self.hist = [n] + self.hist[:-1]
        esperado = 0.5 * self.hzg * DT * self.N
        y = np.einsum('lzk,lk->lz', self.W, n) / esperado - 1.0   # desviación relativa de la Purkinje
        pc = y.reshape(NZ)
        self.y = 0.6 * self.y + 0.4 * pc
        sal = np.clip(-2.0 * self.y, -1, 1) * self.mando          # con todos los pesos en 0 o en 1, el mando entero
        if aprende:
            n0 = self.hist[self.retraso]
            tr = (cf * 0.05).reshape(2, 20)
            alfa = self.alfa_cb or (0.05 if self.hio else self.base_cf * 0.05)
            if self.regla == 'suma':
                self.W += self.eta * (alfa - tr)[:, :, None] * n0[:, None, :]
            elif self.regla == 'signo':
                ant = tr.reshape(2, 10, 2)[:, :, ::-1].reshape(2, 20)
                self.W -= self.eta * (tr - ant)[:, :, None] * n0[:, None, :]
            elif self.regla == 'blanda':
                self.W += self.eta * (alfa * (1 - self.W) ** self.mu_w - tr[:, :, None] * self.W ** self.mu_w) * n0[:, None, :]
            else:
                al = 0.05
                self.W += self.eta * (al * (1 - self.W) - tr[:, :, None] * self.W) * n0[:, None, :]
            np.clip(self.W, 0.0, 1.0, out=self.W)
        return sal

    def episodio(self, nombre, alfa, semilla, aprende, segundos=None):
        m = self.m
        lec = LECCIONES[nombre](m, np.random.default_rng(semilla))
        lec.preparar()
        if self.fase_viva:
            marcar_el_paso(lec.maestro)
        guion = lec.inicio()
        dur = segundos or lec.duracion_s
        q_ejec, v_ejec = m.cin.q.copy(), np.zeros((2, 10))
        gq = np.full((2, 10), np.nan)
        qc = np.stack([self.esq.q[l] for l in LADOS])
        km = math.exp(-DT / 0.08)
        err, sel = [], lec.relevantes.q
        acerca, meta, d0 = 0.0, None, 0.0
        apertura, en_boca, tb = 0.15, None, 0
        cf = np.full(NZ, self.base_cf)
        self.marcha = 1.0 if nombre in ('pasos', 'andar', 'ir_a_comida', 'buscar', 'volver_a_casa') else 0.0
        self.qh = None
        for k in range(int(dur / DT)):
            g = next(guion)
            nuevo = ~np.isnan(g.q)
            emp = nuevo & np.isnan(gq)
            gq[emp] = q_ejec[emp]
            gq = np.where(nuevo, gq + K_GUIA * (np.nan_to_num(g.q) - np.nan_to_num(gq)), np.nan)
            gui = ~np.isnan(gq)
            q_imp = np.where(gui, alfa * np.nan_to_num(gq) + (1 - alfa) * qc, qc)
            v_ejec = (q_imp - q_ejec) / DT
            q_ejec = q_imp
            carga = np.where(gui, np.clip(3 * (qc - q_imp), -1, 1), 0.0)
            # lo que a cada músculo le falta: el flexor cuando la intención se queda por debajo de lo impuesto
            falta = np.stack([np.maximum(-carga, 0), np.maximum(carga, 0)], -1).reshape(NZ)
            hz_io = np.maximum(self.base_cf + 12 * (1 - np.exp(-falta / 0.36)) + self.b_io, 0.0)
            if self.hio and aprende:
                self.r_io += (hz_io - self.r_io) * DT / 20.0
                self.b_io = np.clip(self.b_io + (1.0 - self.r_io) * DT / 20.0, -8.0, 3.0)
            cf = self.rng.poisson(hz_io * DT * 12) / (DT * 12)
            ctx = [0, 0, 0, 0]
            if self.contexto:
                r = 0.0
                if lec.maestro.mirada is not None:
                    d = lec.maestro.mirada()
                    r = max(-1, min(1, lec.maestro.rumbo(d) / 60.0))
                ctx = [max(r, 0), max(-r, 0), 0.5, 0.5]
            u = self.cerebelo(q_imp, v_ejec, ctx, aprende, cf)
            tot = u + self.reflejo * falta
            ant = tot.reshape(-1, 2)[:, ::-1].reshape(NZ)
            self.orden = tot - self.reciproca * np.maximum(ant, 0)
            self.filtro = km * self.filtro + (1 - km) * self.orden
            self.rr = km * self.rr + math.sqrt(1 - km * km) * self.ruido * self.rng.standard_normal(NZ)
            x2 = np.maximum(self.filtro + self.rr - self.ruido, 0) ** 2
            f = (x2 / (x2 + 100)).reshape(2, 10, 2)
            self.esq.paso({l: f[i, :, 0] - f[i, :, 1] for i, l in enumerate(LADOS)}, DT * 1000,
                          rigidez={l: f[i].sum(1) for i, l in enumerate(LADOS)}, postura=m.postura)
            qc = np.stack([self.esq.q[l] for l in LADOS])
            cab = np.where(np.isnan(g.cabeza), 0.0, g.cabeza)
            if not math.isnan(g.boca):
                apertura = g.boca
            accion = {'boca': {'con_bocado': en_boca is not None, 'tragado': False}, 'ojos': {}}
            if en_boca is None and m.en_labios is not None and apertura > 0.3:
                en_boca, tb = m.en_labios, 0
                accion['boca']['con_bocado'] = True
            elif en_boca is not None:
                tb += 1
                if tb >= 12:
                    accion['boca']['tragado'] = True
                    en_boca = None
            m.tras_accion(accion)
            lec.tic(accion, m.paso(q_ejec, cab))
            if lec.maestro.mirada is not None:                    # metros ganados hacia donde mira el maestro
                p = lec.maestro.mirada()
                d = math.hypot(p[0] - m.pos[0], p[2] - m.pos[2])
                if meta is not None and np.allclose(meta, p):
                    acerca += d0 - d
                meta, d0 = p, d
            s = sel & gui
            if s.any():
                err.append(np.abs(qc[s] - gq[s]).mean() / 2)
        r = lec.resultado()
        r['acierto'] = 1 - float(np.mean(err)) if err else float('nan')
        r['hz'] = float(np.abs(self.orden).mean())
        r['acerca'] = 60.0 * acerca / dur
        return r


CLAVE = dict(andar='adelante_por_minuto', pasos='adelante_por_minuto', comer='bocados_por_minuto', ir_a_comida='bocados', descansar='sentado_s')


def main():
    op = dict(x.split('=', 1) for x in sys.argv[1:])
    nombre, minutos = op.get('leccion', 'andar'), float(op.get('minutos', 10))
    b = Banco(op)
    clave = CLAVE.get(nombre)

    def evalua(et):
        W, rr = b.W.copy(), []
        # ensayos cortos: suelto y sin quien lo guíe, en medio minuto acaba parado contra un árbol o el borde del prado
        for s in range(int(op.get('evals', 6))):
            rr.append(b.episodio(nombre, 0.0, 1000 + s, False, segundos=float(op.get('segev', 12))))
        b.W = W
        g1 = b.episodio(nombre, 1.0, 1002, False, segundos=20)
        print(f"  {et:<18} suelto: acierto {np.mean([r['acierto'] for r in rr]):.3f}  {clave} {np.mean([r[clave] for r in rr]):6.2f} ({' '.join(f'{r[clave]:.0f}' for r in rr)})  hacia la meta {np.mean([r['acerca'] for r in rr]):+6.2f}"
              f"   llevado: acierto {g1['acierto']:.3f}   W {b.W.mean():.3f} ({(b.W < 0.02).mean():.2f} en 0, {(b.W > 0.98).mean():.2f} en 1)", flush=True)
        return rr
    print(' '.join(sys.argv[1:]), flush=True)
    t0 = time.time()
    evalua('antes')
    hecho, k, alfa = 0.0, 0, 1.0
    prox = 1.0
    while hecho < minutos:
        a = alfa if op.get('alfa', 'auto') == 'auto' else float(op['alfa'])
        r = b.episodio(nombre, a, 5000 + k, True, segundos=30)
        hecho += 0.5
        k += 1
        if op.get('alfa', 'auto') == 'auto':
            alfa = max(0.2, 1.0 - hecho / (0.7 * minutos))
        if hecho >= prox:
            evalua(f'{hecho:.0f} min (alfa {a:.2f})')
            prox *= 2 if prox < 4 else 1.5
    evalua('al acabar')
    if op.get('pausa'):
        for _ in range(int(float(op['pausa']) * 2)):
            b.episodio('mirar', 0.0, 9000, True, segundos=30)
        evalua(f"tras {op['pausa']} min suelto")
    print(f'  ({time.time() - t0:.0f} s)')


if __name__ == '__main__':
    main()
