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
  optima      no es una sinapsis: cada medio minuto, una regresión con todo lo practicado hasta entonces (`lam`, lo que la
              frena).  Dice lo más que se puede sacar de lo que cuentan las granulosas; mejor con mapa=1 hzg=20
Con fase_viva=1 el maestro sigue el paso del cuerpo: pide lo que toca según cómo están las piernas, no según su reloj.
Con hio=1 la oliva ajusta su excitabilidad para disparar a 1 Hz de media, como la del motor (homeostasis intrínseca de un
minuto): es el equilibrio de Kenyon, Medina y Mauk (1998), en el que potenciación y depresión se compensan.

    python p112_banco.py [leccion=andar] [regla=suma] [mando=8] [husos=10] [hzg=3] [minutos=10] [alfa=auto] [semilla=1]

Para coger y mover cosas (leccion=recoger | pasar), lo que se le puede añadir:
  contexto=N  lo que sabe de la situación: 1, hacia dónde mira; 2, el tacto de la mano ahora y hace `memoria` s; 3, qué toca
              ahora, dicho por el maestro (con trampa: el techo de lo que ayudaría saberlo); 4, si lleva algo o no y desde hace
              cuánto (0, 0,3, 0,8 y 2 s); 5, además, el objeto suelto que le roza la palma (a menos de `roce` m).  `pctx`: a qué
              parte de las dendritas de las granulosas llega
  alfa=auto   la guía se retira poco a poco: de 1 a `alfa_min` en la parte `retira` de la práctica.  Un número: siempre esa
  lento=T     la orden pasa además por un filtro de T ms: lo que tarda en el cerebro (el canal lento del núcleo y el NMDA de las premotoras)
  ayuda=U:E:L el maestro deja intentar y solo lleva el cuerpo, L segundos, cuando el alumno pasa E segundos a más de U de lo que le pide
              (sesion.Ayuda); los primeros `empieza` minutos lo lleva del todo
  ligero=1    el maestro señala el error entero aunque apenas mueva el cuerpo;  meta=1 kg=K  el error es la distancia a la
              postura que pide, y el brazo se acerca a ella en la parte K del camino por tic
  prension=H  reflejo de prensión del recién nacido: H Hz al flexor de los dedos al rozar algo la palma, que se cansa en `adapta_p` s
  lenta=M     memoria lenta: se examina con la media de los pesos en los últimos M minutos (con_rapida=1: con los de ahora);
              `vuelta`: en cuántos minutos la rápida vuelve a ella
  mapa=1      las granulosas de cada lado solo reciben del brazo y del cuello de ese lado (como «sep» en el genoma)
  cerca=Q     en «recoger» y «pasar», el maestro sin guion: cierra o abre la mano cuando al hombro y al codo les falta menos de Q
  fases=1     al acabar, la postura del brazo en cada fase del guion frente a la que pide el maestro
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
from entrenamiento.sesion import K_GUIA, LADOS, Ayuda            # noqa: E402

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
        self.lento_ms, self.sal_f = g('lento', 0.0), np.zeros(NZ)  # lo que tarda de más la orden en llegar al músculo (un filtro de tantos ms)
        self.copia, self.contexto, self.memoria = g('copia', 1), g('contexto', 0), g('memoria', 0.4)
        self.ligero = g('ligero', 0)                              # 1: el maestro señala el error entero aunque apenas mueva el cuerpo
        # meta=1: el maestro tira hacia donde quiere llegar y lleva el brazo poco a poco («kg», parte del camino por tic); la carga es la
        # distancia entre lo que quiere el alumno y esa meta, no entre lo que quiere y por dónde va el brazo
        self.meta, self.kg = g('meta', 0), g('kg', K_GUIA)
        # desvio=F:S  la regla con signo aprende lo que el error se aparta de su media de los últimos S segundos; de esa media, solo la
        # parte 1 - F.  Sin él, el peso medio persigue a cada fase del gesto y no queda guardado qué toca en cada una
        f_, _, t_ = op.get('desvio', '0:5').partition(':')
        self.desvio, self.t_desvio, self.media_e = float(f_), float(t_ or 5), np.zeros((2, 20))
        # pre=F:S  la fibra paralela escribe según lo que se aparta de su propia actividad media de los últimos S segundos (de esa media se quita
        # la parte F).  Lo que todas las fibras hacen siempre no distingue una postura de otra: sin quitarlo, corregir en una corrige en todas
        f_, _, t_ = op.get('pre', '0:60').partition(':')
        self.pre, self.t_pre, self.n_media = float(f_), float(t_ or 60), np.zeros((2, self.N), np.float32)
        self.piso = g('piso', 0.0)                                # con «ayuda»: lo que guía el maestro mientras no lleva el cuerpo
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
        self.nctx = {3: 8, 4: 8, 5: 8}.get(self.contexto, 4)      # 3: qué toca ahora, dicho por el maestro; 4: el tacto y cuánto hace
        #                                                           5: además nota el objeto suelto que tiene en la palma
        self.prension, self.adapta_p, self.roce = g('prension', 0.0), g('adapta_p', 0.5), g('roce', 0.12)   # reflejo de prensión: Hz, s, m
        self.pctx = g('pctx', 0.1)
        self.nm = NZ + (NZ if self.copia else 0) + self.nctx + 4
        # cada granulosa de un lado: 4 musgosas; tres de cada cuatro, de su lado del cuerpo
        self.con = np.zeros((2, self.N, 4), np.int64)
        for l in (0, 1):
            lado = np.where(r.random((self.N, 4)) < 0.75, l, 1 - l)
            m = r.integers(0, 20, (self.N, 4)) + 20 * lado
            if g('mapa', 0):                                      # solo los músculos del brazo y del cuello de su lado, como con «sep» en el genoma
                m = r.integers(10, 20, (self.N, 4)) + 20 * l
            if self.copia:
                m = m + NZ * (r.random((self.N, 4)) < 0.3)
            if self.contexto:
                c = r.random((self.N, 4)) < self.pctx
                m = np.where(c, self.nm - 4 - self.nctx + r.integers(0, self.nctx, (self.N, 4)), m)
            if self.cpg:
                c = r.random((self.N, 4)) < self.pcpg
                m = np.where(c, self.nm - 4 + r.integers(0, 4, (self.N, 4)), m)
            self.con[l] = m
        self.W = np.full((2, 20, self.N), 0.5, np.float32)
        # memoria lenta: la media de los pesos en los últimos `lenta` minutos de práctica, a la que la rápida vuelve en `vuelta` minutos
        # (0: no vuelve).  Con lenta > 0, se examina con ella
        self.lenta, self.vuelta, self.WL = g('lenta', 0.0), g('vuelta', 0.0), self.W.copy()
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
        # regla=optima: nada que ver con una sinapsis; la mejor lectura lineal de las granulosas que se puede sacar de lo practicado (regresión
        # con todo lo visto).  Es el techo de cualquier regla: si con ella no se aprende, falta información y no otra regla
        self.sumas, self.relev = {}, None
        self.visto, self.lam = [], g('lam', 30.0)

    def optima(self):
        """Una regresión por articulación con todo lo practicado: granulosas -> la orden que habría llevado a la meta."""
        for X, Y, V in [self.visto.pop()]:                               # (tics, lado, ...); V, las articulaciones que el maestro guiaba
            for l in (0, 1):
                v = V[:, l].any(0) & self.relev[l]
                if v.any():
                    t_ = V[:, l][:, v].all(1)
                    x = X[t_, l].astype(np.float32)
                    a = self.sumas.setdefault(l, [np.zeros((self.N, self.N)), np.zeros((self.N, 10))])
                    a[0] += x.T @ x
                    a[1] += x.T @ (Y[t_, l] * v).astype(np.float32)
                    A = a[0] + self.lam * np.eye(self.N)
                    D = -np.linalg.solve(A, a[1][:, v]) * (0.5 * self.hzg * DT * self.N) / self.mando      # W del flexor menos W del extensor
                    for s, d in zip(np.nonzero(v)[0], D.T):
                        self.W[l, 2 * s], self.W[l, 2 * s + 1] = np.clip(0.5 + 0.5 * d, 0, 1), np.clip(0.5 - 0.5 * d, 0, 1)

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
        x[-4 - self.nctx:-4] = ctx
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
        if self.lento_ms:
            self.sal_f += (sal - self.sal_f) * (1.0 - math.exp(-DT * 1000.0 / self.lento_ms))
            sal = self.sal_f.copy()
        if aprende:
            n0 = self.hist[self.retraso]
            if self.pre:
                self.n_media += (n0 - self.n_media) * (1.0 - math.exp(-DT / self.t_pre))
                n0 = n0 - self.pre * self.n_media
            tr = (cf * 0.05).reshape(2, 20)
            alfa = self.alfa_cb or (0.05 if self.hio else self.base_cf * 0.05)
            if self.regla == 'optima':
                pass
            elif self.regla == 'suma':
                self.W += self.eta * (alfa - tr)[:, :, None] * n0[:, None, :]
            elif self.regla == 'signo':
                e_ = tr - tr.reshape(2, 10, 2)[:, :, ::-1].reshape(2, 20)
                if self.desvio:
                    self.media_e += (e_ - self.media_e) * (1.0 - math.exp(-DT / self.t_desvio))
                    e_ = e_ - self.desvio * self.media_e
                self.W -= self.eta * e_[:, :, None] * n0[:, None, :]
            elif self.regla == 'blanda':
                self.W += self.eta * (alfa * (1 - self.W) ** self.mu_w - tr[:, :, None] * self.W ** self.mu_w) * n0[:, None, :]
            else:
                al = 0.05
                self.W += self.eta * (al * (1 - self.W) - tr[:, :, None] * self.W) * n0[:, None, :]
            if self.lenta:
                self.WL += (self.W - self.WL) * (DT / 60.0 / self.lenta)
                if self.vuelta:
                    self.W += (self.WL - self.W) * (DT / 60.0 / self.vuelta)
            np.clip(self.W, 0.0, 1.0, out=self.W)
        return sal

    def episodio(self, nombre, alfa, semilla, aprende, segundos=None, ayuda=None):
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
        self.traza = []
        acerca, meta, d0 = 0.0, None, 0.0
        apertura, en_boca, tb = 0.15, None, 0
        cf, toca, habit = np.full(NZ, self.base_cf), [], 0.0
        reg = []
        self.marcha = 1.0 if nombre in ('pasos', 'andar', 'ir_a_comida', 'buscar', 'volver_a_casa') else 0.0
        self.qh = None
        for k in range(int(dur / DT)):
            g = next(guion)
            nuevo = ~np.isnan(g.q)
            if ayuda is not None:
                rel_ = sel & nuevo
                alfa, coge = ayuda.paso(np.abs(qc - np.nan_to_num(g.q))[rel_].max() if rel_.any() else 0.0)
                if coge:
                    gq[:] = np.nan                                # parte de donde está el cuerpo
                alfa = max(alfa, self.piso)
            emp = nuevo & np.isnan(gq)
            gq[emp] = q_ejec[emp]
            gq = np.where(nuevo, gq + self.kg * (np.nan_to_num(g.q) - np.nan_to_num(gq)), np.nan)
            gui = ~np.isnan(gq)
            q_imp = np.where(gui, alfa * np.nan_to_num(gq) + (1 - alfa) * qc, qc)
            v_ejec = (q_imp - q_ejec) / DT
            q_ejec = q_imp
            if self.meta:
                carga = np.where(gui, np.clip(3 * (1.0 if self.ligero and alfa else alfa) * (qc - np.nan_to_num(g.q)), -1, 1), 0.0)
            else:
                carga = np.where(gui, np.clip(3 * (qc - (np.nan_to_num(gq) if self.ligero and alfa < 1 and aprende else q_imp)), -1, 1), 0.0)
            # lo que a cada músculo le falta: el flexor cuando la intención se queda por debajo de lo impuesto
            falta = np.stack([np.maximum(-carga, 0), np.maximum(carga, 0)], -1).reshape(NZ)
            hz_io = np.maximum(self.base_cf + 12 * (1 - np.exp(-falta / 0.36)) + self.b_io, 0.0)
            if self.hio and aprende:
                self.r_io += (hz_io - self.r_io) * DT / 20.0
                self.b_io = np.clip(self.b_io + (1.0 - self.r_io) * DT / 20.0, -8.0, 3.0)
            cf = self.rng.poisson(hz_io * DT * 12) / (DT * 12)
            ctx = [0] * self.nctx
            en_palma = m.mano[1] is None and any(np.linalg.norm(m.pos_objeto(o) - m.en_mundo(m.cin.mano[1])) < self.roce for o in m.sueltos()) \
                if self.contexto == 5 or self.prension else False
            if self.contexto:
                r = 0.0
                if lec.maestro.mirada is not None:
                    d = lec.maestro.mirada()
                    r = max(-1, min(1, lec.maestro.rumbo(d) / 60.0))
                if self.nctx == 4:
                    ctx = [max(r, 0), max(-r, 0), 0.5, 0.5]
                if self.contexto == 3:
                    i = dict(esperar=0, preparar=0, alcanzar=1, coger=2, recoger=3, sostener=4, acercar=5, soltar=6, retirar=7).get(g.fase, 0)
                    ctx = [float(i == k_) for k_ in range(8)]
                if self.contexto == 4:                            # lleva algo / no lleva nada, con cuatro memorias de cada cosa
                    t_ = float(m.mano[1] is not None)
                    if not toca:
                        toca.append(np.full(8, 0.0))
                    ta = np.array([0.0, 0.3, 0.8, 2.0])
                    u_ = np.concatenate([np.full(4, t_), np.full(4, 1.0 - t_)])
                    ka = np.tile(np.where(ta > 0, 1 - np.exp(-DT / np.maximum(ta, 1e-6)), 1.0), 2)
                    toca[0] = toca[0] + ka * (u_ - toca[0])
                    ctx = list(toca[0])
                if self.contexto == 5:
                    t_, p_ = float(m.mano[1] is not None), float(en_palma)
                    u_ = np.array([t_, t_, t_, t_, 1.0 - t_, 1.0 - t_, p_, p_])
                    ta = np.array([0.0, 0.3, 0.8, 2.0, 0.0, 0.8, 0.0, 0.3])
                    if not toca:
                        toca.append(np.zeros(8))
                    toca[0] = toca[0] + np.where(ta > 0, 1 - np.exp(-DT / np.maximum(ta, 1e-6)), 1.0) * (u_ - toca[0])
                    ctx = list(toca[0])
                if self.contexto == 2:                            # el tacto de la mano derecha: lleva algo, toca algo; ahora y hace un rato
                    toca.append((float(m.mano[1] is not None), float(m.solido(*m.en_mundo(m.cin.dedos[1])))))
                    antes = toca[max(0, len(toca) - 1 - int(self.memoria / DT))]
                    ctx = [toca[-1][0], antes[0], toca[-1][1], antes[1]]
            u = self.cerebelo(q_imp, v_ejec, ctx, aprende, cf)
            if aprende and self.regla == 'optima':
                # la orden que lleva a esa postura desde la de reposo: la fuerza que hace falta (Esqueleto) y los Hz que la reclutan, x²/(x²+100)
                meta_q = np.clip(np.nan_to_num(g.q), -0.95, 0.95)
                d_ = meta_q - self.esq.reposo(m.postura)
                fz_ = np.clip(np.abs(d_) / (self.esq.GANANCIA * (1.0 - self.esq.LARGO * np.sign(d_) * meta_q)), 0.0, 0.95)
                reg.append((self.hist[0].copy(), np.sign(d_) * (self.ruido + 10.0 * np.sqrt(fz_ / (1 - fz_))) * (fz_ > 0.004), gui))
            tot = u + self.reflejo * falta
            if self.prension:                                     # el flexor de los dedos de la mano derecha, con su adaptación
                habit += (1 - math.exp(-DT / self.adapta_p)) * (float(en_palma) - habit)
                tot[1 * 20 + 9 * 2] += self.prension * max(0.0, float(en_palma) - habit)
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
            self.traza.append((g.fase, qc[1, 6], qc[1, 7], qc[1, 9], gq[1, 6], gq[1, 7], gq[1, 9], float(m.mano[1] is not None)))
            s = sel & gui
            if s.any():
                err.append(np.abs(qc[s] - gq[s]).mean() / 2)
        if reg:
            self.relev = sel
            self.visto.append([np.array([x[i] for x in reg]) for i in range(3)])
            self.optima()
        r = lec.resultado()
        r['acierto'] = 1 - float(np.mean(err)) if err else float('nan')
        r['hz'] = float(np.abs(self.orden).mean())
        if ayuda is not None:
            r['ayudado'], r['ayudas'] = ayuda.ayudado / max(ayuda.tics, 1), ayuda.veces
        r['acerca'] = 60.0 * acerca / dur
        return r


CLAVE = dict(andar='adelante_por_minuto', pasos='adelante_por_minuto', comer='bocados_por_minuto', ir_a_comida='bocados', descansar='sentado_s',
             recoger='movidos_por_minuto', pasar='movidos_por_minuto')


def main():
    op = dict(x.split('=', 1) for x in sys.argv[1:])
    nombre, minutos = op.get('leccion', 'andar'), float(op.get('minutos', 10))
    b = Banco(op)
    clave = CLAVE.get(nombre)
    LECCIONES['recoger'].CERCA_Q = float(op.get('cerca', 0.0))        # y «pasar», que lo hereda

    agarres = lambda rr: f"  agarres {np.mean([r['agarres'] * 60 / r['segundos'] for r in rr]):.1f}" if 'agarres' in rr[0] else ''

    def evalua(et):
        W, rr = b.W.copy(), []
        if b.lenta and op.get('con_rapida') != '1':
            b.W = b.WL.copy()
        # ensayos cortos: suelto y sin quien lo guíe, en medio minuto acaba parado contra un árbol o el borde del prado
        for s in range(int(op.get('evals', 6))):
            rr.append(b.episodio(nombre, 0.0, 1000 + s, False, segundos=float(op.get('segev', 12))))
        g1 = b.episodio(nombre, 1.0, 1002, False, segundos=20)
        b.W = W
        print(f"  {et:<18} suelto: acierto {np.mean([r['acierto'] for r in rr]):.3f}  {clave} {np.mean([r[clave] for r in rr]):6.2f} ({' '.join(f'{r[clave]:.0f}' for r in rr)}){agarres(rr)}  hacia la meta {np.mean([r['acerca'] for r in rr]):+6.2f}"
              f"   llevado: acierto {g1['acierto']:.3f}   W {b.W.mean():.3f} ({(b.W < 0.02).mean():.2f} en 0, {(b.W > 0.98).mean():.2f} en 1)", flush=True)
        return rr
    print(' '.join(sys.argv[1:] + [f'CEREBRO_CUERPO={x}' for x in [os.environ.get('CEREBRO_CUERPO')] if x]), flush=True)
    t0 = time.time()
    evalua('antes')
    hecho, k, alfa = 0.0, 0, 1.0
    prox = 1.0
    while hecho < minutos:
        a = alfa if op.get('alfa', 'auto') == 'auto' else float(op['alfa'])
        ay = Ayuda(*(float(x) for x in op['ayuda'].split(':'))) if 'ayuda' in op and hecho >= float(op.get('empieza', 1)) - 1e-9 else None
        r = b.episodio(nombre, a if ay is None and 'ayuda' not in op else 1.0, 5000 + k, True, segundos=30, ayuda=ay)
        hecho += 0.5
        k += 1
        if op.get('alfa', 'auto') == 'auto':
            alfa = max(float(op.get('alfa_min', 0.2)), 1.0 - hecho / (float(op.get('retira', 0.7)) * minutos))
        if hecho >= prox:
            evalua(f'{hecho:.0f} min (alfa {a:.2f})' if ay is None else f"{hecho:.0f} min ({r['ayudas']:.0f} ayudas, {r['ayudado']:.0%})")
            prox *= 2 if prox < 4 else 1.5
    evalua('al acabar')
    if op.get('fases'):
        for a_ in (0.0, 1.0):
            T = []
            for s in range(4):
                b.episodio(nombre, a_, 1000 + s, False, segundos=30)
                T += b.traza
            print('  suelto' if a_ == 0 else '  llevado', '(fase, tiempo: hombro, codo y dedos, lo que quiere él / lo que pide el maestro)')
            for f in dict.fromkeys(x[0] for x in T):
                z = np.array([x[1:] for x in T if x[0] == f], float)
                me = np.ma.masked_invalid(z).mean(0).filled(np.nan)
                print(f"    {f:<10} {len(z) / len(T):4.0%}  " + '  '.join(f'{me[i]:+.2f}/{me[i + 3]:+.2f}' for i in range(3)) + f"   dedos: por encima de 0,2 el {np.mean(z[:, 2] > 0.2):.0%}, por debajo de -0,5 el {np.mean(z[:, 2] < -0.5):.0%}")
    if op.get('pausa'):
        for _ in range(int(float(op['pausa']) * 2)):
            b.episodio('mirar', 0.0, 9000, True, segundos=30)
        evalua(f"tras {op['pausa']} min suelto")
    print(f'  ({time.time() - t0:.0f} s)')


if __name__ == '__main__':
    main()
