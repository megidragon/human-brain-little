# -*- coding: utf-8 -*-
"""
Una sesión de entrenamiento: el cerebro vive en el mundo de entrenamiento con el maestro al lado.

En cada tic (50 ms, el de Minecraft):

1. El maestro dice qué quiere (maestro.Guia).  Sus objetivos se suavizan con 100 ms.

2. Control compartido.  Cada articulación que guía el maestro se le impone al cuerpo en
       α·maestro + (1-α)·cerebro,
   como hace la Madre en el mod cuando lleva un brazo.  La propiocepción nota el ángulo impuesto y
   la carga, 3·(lo que quiere el cerebro - lo impuesto): la diferencia entre lo que el cerebro
   manda y lo que pasa.  Por la oliva inferior llega al cerebelo como señal de error.  La cabeza y
   la boca se mezclan igual.  Lo que el maestro no guía lo mueve el cerebro solo, y los ojos y los
   párpados nunca se guían.

3. «Lo que quiere el cerebro» es su intención propia: adonde llevaría su fuerza el cuerpo si nadie lo
   sujetara (`libre`, el esqueleto de la interfaz al que nunca se le impone nada); y lo mismo para la
   mandíbula.

4. En los canales que cuentan en la lección se compara esa intención con el maestro:
   - acierto = 1 - el error medio (0-1): cuánto se parece;
   - ganancia = lo que el cerebro se acerca al maestro más que su postura de costumbre (la media de su
     propia intención en los últimos 10 s): positiva si se mueve hacia donde va el maestro, 0 si no
     hace nada, negativa si va al revés.  La ganancia decide el premio (premio.py).  El acierto solo
     no sirve: es alto cuando el maestro apenas pide nada (la comida justo delante), haga lo que
     haga el cerebro.
   - parte = ganancia total / lo que el maestro se aparta de la costumbre del cerebro: la parte del
     movimiento que el cerebro ya hace solo (1 todo, 0 nada).

5. Dos métodos (python -m entrenamiento entrenar --metodo ...):
   - «partes» (el de ahora): el maestro suelta el cuerpo (α = 0) y el premio de cada episodio mira una
     sola parte del cuerpo (lecciones.partes: una pierna, un brazo, la cabeza...), por turno.  Con el
     cuerpo suelto, lo que se premia lo ha hecho el cerebro; y con el premio en dos articulaciones,
     sigue a las neuronas que las mueven.  Repartido entre veinte no se distingue del azar (estudio,
     apartados 21 y 22).  Cada cierto número de episodios el maestro puede llevar el cuerpo sin premio
     (una demostración).
   - «guia» (el primero): α empieza en 1 (el maestro lleva el cuerpo) y, después de cada episodio,
     α = 1 - parte (media móvil, entre 0,2 y 1).  No enseñó: mientras el maestro lleva el cuerpo, el
     premio no depende de lo que hace el cerebro.

La evaluación es la misma lección con α = 0, sin premio y con el aprendizaje parado: el cuerpo lo
mueve solo el cerebro, y se mide lo que hace.
"""
import math
import time

import numpy as np

from cerebro.genoma.salidas import SEGMENTOS
from cerebro.sueno import PRESION_TONICA

from .cinematica import LADOS
from .mundo import TIC_S
from .premio import Premio

DT_MS = 50
K_MAND = 1.0 - math.exp(-DT_MS / 100.0)         # la mandíbula (Boca)
K_GUIA = 1.0 - math.exp(-DT_MS / 100.0)         # suavizado de los objetivos del maestro
K_COSTUMBRE = 1.0 - math.exp(-DT_MS / 10000.0)  # la postura de costumbre del cerebro: su intención de los últimos 10 s
NOMBRES = [[f'{s}_{lado}' for s in SEGMENTOS] for lado in LADOS]


class Compas:
    """El maestro que lleva las piernas le toma el compás al alumno: cuando nota que la izquierda empieza el paso (el flexor del
    generador de la médula toma el relevo), adelanta o atrasa el suyo una parte `sigue` de lo que se separan.  Si no, los dos ritmos se
    cruzan y lo que se aprende en un momento del paso se desaprende en el siguiente (estudio, apartado 25)."""
    RELEVO = 0.42            # fase del maestro cuando el flexor izquierdo toma el relevo

    def __init__(self, c):
        self.c, r = c, c.red
        self.ids = [np.arange(*r.rango(f'med.marcha.{h}.centro', g)) for h in 'ID' for g in ('flexor', 'extensor')] \
            if 'med.marcha.I.centro' in r.nombres else []
        self.reiniciar()

    def reiniciar(self):
        self.x, self.antes = 0.0, None

    def paso(self, maestro, sigue):
        if not self.ids or not sigue:
            return
        self.c.al_dia('cuenta')
        n = [int(self.c.red.cuenta[i].sum()) for i in self.ids]
        if self.antes is not None:
            d = [a - b for a, b in zip(n, self.antes)]
            x = self.x + 0.5 * ((d[0] - d[1]) - (d[2] - d[3]) - self.x)
            if self.x < 0 <= x:
                maestro.fase = (maestro.fase + sigue * ((self.RELEVO - maestro.fase + 0.5) % 1.0 - 0.5)) % 1.0
            self.x = x
        self.antes = n


class Ayuda:
    """Cuánto lleva el maestro el cuerpo en cada momento (α), cuando deja que el alumno lo intente y solo ayuda si se equivoca.

    El alumno va solo.  Cuando lleva `espera` segundos con alguna articulación de la lección a más de `umbral` de donde se la pediría el
    maestro, este coge el cuerpo tal como está, lo lleva a su sitio y lo suelta al cabo de `lleva` segundos.

    Con el cuerpo llevado siempre del todo, la postura del alumno es en todo momento la que pide el maestro (correlación 1,00:
    estudios/aprendizaje/p123_lectura.py), y lo primero que se aprende es a querer la postura en la que ya se está: al soltarlo, se queda
    donde está o agranda lo que tiembla.  Aquí se practica desde las posturas a las que el alumno llega por su cuenta, que son desde las que
    tendrá que saber volver."""

    def __init__(self, umbral=0.25, espera=0.3, lleva=0.5):
        self.umbral, self.espera, self.lleva = umbral, espera, lleva
        self.reiniciar()

    def reiniciar(self):
        self.mal, self.queda, self.veces, self.ayudado, self.tics = 0.0, 0.0, 0, 0, 0

    def paso(self, lejos):
        """`lejos`: lo que más se aparta la intención del alumno de lo que pide el maestro.  Devuelve (α, si acaba de cogerlo)."""
        self.tics += 1
        if self.queda > 0:
            self.queda -= TIC_S
            self.ayudado += 1
            return 1.0, False
        self.mal = self.mal + TIC_S if lejos > self.umbral else 0.0
        if self.mal < self.espera:
            return 0.0, False
        self.mal, self.queda = 0.0, self.lleva
        self.veces += 1
        self.ayudado += 1
        return 1.0, True


class Sesion:
    SIGUE = 0.6              # cuánto sigue el maestro el compás del alumno (solo con el genoma que tiene generador de pasos)

    def __init__(self, cuerpo, mundo, rng, premio='dulce'):
        self.cu = cuerpo
        self.m = mundo
        self.rng = rng
        self.premio = Premio(premio, rng)
        self.qc = np.zeros((2, 10))             # intención propia del cerebro (Esqueleto.libre)
        self.mand = 0.15
        self.cab_c = np.zeros(3)
        self.q_ejec = np.zeros((2, 10))
        self._g_q = np.full((2, 10), np.nan)
        self._g_cab = np.full(3, np.nan)
        self._g_boca = np.nan
        self.costumbre = None                    # (q, cabeza, mandíbula): la intención media reciente del cerebro
        self.compas, self.sigue = Compas(cuerpo.c), self.SIGUE
        self.adapta, self._habitual = None, {}   # ENSAYO: (parte, segundos) de la carga de costumbre que deja de contar como error

    # ---------------------------------------------------------------- intención del cerebro
    def _intencion(self, accion):
        self.qc = np.stack([self.cu.esqueleto.libre[lado] for lado in LADOS])
        mu = self.cu.musculos
        obj = min(1.0, max(0.0, 0.15 + 2.5 * (mu.par('apertura_mandibula') - mu.par('cierre_mandibula'))))
        self.mand += K_MAND * (obj - self.mand)
        c = accion['cabeza']
        self.cab_c[:] = (c['giro'], c['cabeceo'], c['ladeo'])

    def _suavizar(self, g):
        """Objetivos del maestro suavizados; un canal que empieza a guiarse parte de donde está el cuerpo."""
        nuevo = ~np.isnan(g.q)
        empieza = nuevo & np.isnan(self._g_q)
        self._g_q[empieza] = self.q_ejec[empieza]
        self._g_q = np.where(nuevo, self._g_q + K_GUIA * (np.nan_to_num(g.q) - np.nan_to_num(self._g_q)), np.nan)
        nuevo_c = ~np.isnan(g.cabeza)
        empieza_c = nuevo_c & np.isnan(self._g_cab)
        self._g_cab[empieza_c] = np.array([self.m.cin.giro, self.m.cin.cabeceo, self.m.cin.ladeo])[empieza_c]
        self._g_cab = np.where(nuevo_c, self._g_cab + K_GUIA * (np.nan_to_num(g.cabeza) - np.nan_to_num(self._g_cab)),
                               np.nan)
        if math.isnan(g.boca):
            self._g_boca = np.nan
        else:
            b0 = self.cu.boca.apertura if math.isnan(self._g_boca) else self._g_boca
            self._g_boca = b0 + K_GUIA * (g.boca - b0)

    def _lejos(self, rel, g):
        """Lo que más se aparta la intención del alumno de lo que pide el maestro, en lo que cuenta en la lección (0-2)."""
        x = [np.abs(self.qc - g.q)[rel.q & ~np.isnan(g.q)], np.abs(self.cab_c - g.cabeza)[rel.cabeza & ~np.isnan(g.cabeza)]]
        if rel.boca and not math.isnan(g.boca):
            x.append(np.array([2.0 * abs(self.mand - g.boca)]))
        x = np.concatenate(x)
        return float(x.max()) if x.size else 0.0

    def _carga(self, canal, x):
        """La carga que nota el alumno en un canal que le llevan, entre -1 y 1."""
        if self.adapta:
            parte, tau = self.adapta
            m = self._habitual.get(canal, 0.0)
            self._habitual[canal] = m + (1.0 - math.exp(-TIC_S / tau)) * (x - m)
            x -= parte * m
        return round(float(np.clip(x, -1, 1)), 4)

    # ---------------------------------------------------------------- un episodio
    def _errores(self, rel, guiadas, guiada_c, cq, cc, cm):
        """Error (0-1) de la intención del cerebro y de su costumbre frente al maestro, en los canales de `rel`."""
        e_cerebro, e_costumbre = [], []
        sel = rel.q & guiadas
        if sel.any():
            e_cerebro.extend(np.abs(self.qc[sel] - self._g_q[sel]) / 2.0)
            e_costumbre.extend(np.abs(cq[sel] - self._g_q[sel]) / 2.0)
        sel_c = rel.cabeza & guiada_c
        if sel_c.any():
            e_cerebro.extend(np.abs(self.cab_c[sel_c] - self._g_cab[sel_c]) / 2.0)
            e_costumbre.extend(np.abs(cc[sel_c] - self._g_cab[sel_c]) / 2.0)
        if rel.boca and not math.isnan(self._g_boca):
            e_cerebro.append(abs(self.mand - self._g_boca))
            e_costumbre.append(abs(cm - self._g_boca))
        return np.array(e_cerebro, float), np.array(e_costumbre, float)

    def episodio(self, leccion, alfa, entrenar=True, registro_tics=None, foco=None, premiar=True, medir=None, ayuda=None):
        """Vive una lección durante su duración.  Devuelve el resumen del episodio.

        foco      (nombre, Relevantes): la parte del cuerpo que mira el premio en este episodio (None: todos los
                  canales de la lección).  El acierto se mide siempre con todos.
        premiar   False: sin premio en este episodio (una demostración del maestro).
        medir     [(nombre, Relevantes)]: da además el acierto de cada una de esas partes del cuerpo.
        ayuda     una Ayuda: el maestro solo lleva el cuerpo cuando el alumno se equivoca (`alfa` no cuenta)."""
        cu, m, c = self.cu, self.m, self.cu.c
        flags = (c.aprendizaje, c.estructural)
        if not entrenar:
            c.aprendizaje = c.estructural = False
        leccion.preparar()
        # la presión de sueño, fija la de la hora de la lección: el entrenamiento no tiene días ni noches, y con la
        # que sube despierta el alumno se dormiría en las lecciones de día
        c.sueno.fija = PRESION_TONICA if leccion.presion is None else leccion.presion
        guion = leccion.inicio()
        self.premio.reiniciar()
        rel = leccion.relevantes
        nombre_foco = foco[0] if foco else None
        if nombre_foco != getattr(self, '_foco', None):     # otra parte del cuerpo: su listón empieza de nuevo
            self.premio.historia.clear()
            self._foco = nombre_foco
        suma_foco, n_foco = 0.0, 0
        por_parte = {nombre: [0.0, 0] for nombre, _ in (medir or ())}
        n = int(round(leccion.duracion_s / TIC_S))
        suma_acierto, n_acierto, premios = 0.0, 0, 0
        suma_ganancia, suma_lejos, suma_ganado = 0.0, 0.0, 0.0
        da, vta = [], []
        t0 = time.time()
        self.q_ejec = m.cin.q.copy()
        self._g_q[:] = np.nan
        self._g_cab[:] = np.nan
        self._g_boca = np.nan
        self.compas.reiniciar()
        if ayuda is not None:
            ayuda.reiniciar()
        try:
            for k in range(n):
                g = next(guion)
                if ayuda is not None:
                    alfa, coge = ayuda.paso(self._lejos(rel, g))
                    if coge:                                    # parte de donde está el cuerpo
                        self._g_q[:] = self._g_cab[:] = self._g_boca = np.nan
                self._suavizar(g)
                obs = m.observar()
                guiadas = ~np.isnan(self._g_q)
                q_imp = np.where(guiadas, alfa * np.nan_to_num(self._g_q) + (1.0 - alfa) * self.qc, 0.0)
                if guiadas.any():
                    art = {}
                    for l, s in zip(*np.nonzero(guiadas)):
                        art[NOMBRES[l][s]] = dict(angulo=round(float(q_imp[l, s]), 4),
                                                  velocidad=round(float((q_imp[l, s] - self.q_ejec[l, s]) / TIC_S), 4),
                                                  carga=self._carga((l, s), 3.0 * (self.qc[l, s] - q_imp[l, s])))
                    obs['articulaciones'] = art
                # lo mismo con la cabeza y la boca: si no se le dice cuánto se aparta de donde se las llevan, no puede aprenderlas
                llevada = {}
                for i, nombre in enumerate(('giro', 'cabeceo')):
                    if not math.isnan(self._g_cab[i]):
                        llevada[nombre] = alfa * (self.cab_c[i] - self._g_cab[i])
                if not math.isnan(self._g_boca):
                    llevada['mandibula'] = alfa * (self.mand - self._g_boca)
                    cu.boca.apertura = alfa * self._g_boca + (1.0 - alfa) * self.mand
                if llevada:
                    obs['cabeza_llevada'] = {k: self._carga(k, 3.0 * v) for k, v in llevada.items()}
                if entrenar and premiar:
                    self.premio.observacion(obs)
                accion = cu.paso(obs)
                m.tras_accion(accion)
                self._intencion(accion)
                if alfa > 0:
                    self.compas.paso(leccion.maestro, self.sigue)
                if self.costumbre is None:
                    self.costumbre = [self.qc.copy(), self.cab_c.copy(), self.mand]
                cq, cc, cm = self.costumbre
                propio = np.stack([cu.esqueleto.q[lado] for lado in LADOS])
                self.q_ejec = np.where(guiadas, q_imp, propio)
                guiada_c = ~np.isnan(self._g_cab)
                cab = np.where(guiada_c, alfa * np.nan_to_num(self._g_cab) + (1.0 - alfa) * self.cab_c, self.cab_c)
                andado = m.paso(self.q_ejec, cab)
                # la intención del cerebro frente al maestro, en lo que cuenta en la lección (errores 0-1)
                ec, eh = self._errores(rel, guiadas, guiada_c, cq, cc, cm)
                ganancia = None
                if ec.size:
                    acierto = 1.0 - float(ec.mean())
                    ganancia = float((eh - ec).mean())
                    suma_acierto += acierto
                    suma_ganancia += ganancia
                    n_acierto += 1
                    suma_lejos += float(eh.sum())
                    suma_ganado += float((eh - ec).sum())
                ganancia_premio = ganancia
                if foco:                                    # el premio mira solo una parte del cuerpo
                    fc, fh = self._errores(foco[1], guiadas, guiada_c, cq, cc, cm)
                    ganancia_premio = float((fh - fc).mean()) if fc.size else None
                    if fc.size:
                        suma_foco += 1.0 - float(fc.mean())
                        n_foco += 1
                for nombre, rp in (medir or ()):
                    pc, _ = self._errores(rp, guiadas, guiada_c, cq, cc, cm)
                    if pc.size:
                        por_parte[nombre][0] += 1.0 - float(pc.mean())
                        por_parte[nombre][1] += 1
                if entrenar and premiar and self.premio.paso(ganancia_premio):
                    premios += 1
                self.costumbre = [cq + K_COSTUMBRE * (self.qc - cq), cc + K_COSTUMBRE * (self.cab_c - cc),
                                  cm + K_COSTUMBRE * (self.mand - cm)]
                leccion.tic(accion, andado)
                an = accion.get('animo') or {}
                if 'DA_accumbens' in an:
                    da.append(an['DA_accumbens'])
                if 'dopamina' in an:
                    vta.append(an['dopamina'])
                if registro_tics is not None and k % 4 == 0:
                    registro_tics.append(dict(t=round(k * TIC_S, 2), fase=g.fase, ganancia=ganancia, alfa=alfa,
                                              x=round(float(m.pos[0]), 3), z=round(float(m.pos[2]), 3),
                                              yaw=round(float(m.yaw), 1), postura=m.postura))
        finally:
            c.aprendizaje, c.estructural = flags
        if ayuda is not None:
            alfa = ayuda.ayudado / max(ayuda.tics, 1)
        r = dict(leccion=leccion.nombre, alfa=round(alfa, 3), entrenar=entrenar,
                 acierto=round(suma_acierto / n_acierto, 4) if n_acierto else None,
                 ganancia=round(suma_ganancia / n_acierto, 5) if n_acierto else None,
                 parte=round(suma_ganado / suma_lejos, 4) if suma_lejos > 1e-9 else None,
                 premios=premios, segundos=round(n * TIC_S, 1), reloj_s=round(time.time() - t0, 1),
                 da_accumbens=round(float(np.mean(da)), 4) if da else None,
                 vta_hz=round(float(np.mean(vta)), 3) if vta else None)
        for nombre, (suma, cuenta) in por_parte.items():
            if cuenta:
                r[f'ac_{nombre}'] = round(suma / cuenta, 4)
        if foco:
            r['foco'] = nombre_foco
            r['acierto_foco'] = round(suma_foco / n_foco, 4) if n_foco else None
        r.update({k: (round(v, 4) if isinstance(v, float) else v) for k, v in leccion.resultado().items()})
        return r
