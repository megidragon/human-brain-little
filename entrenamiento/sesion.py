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

3. «Lo que quiere el cerebro» es su intención propia: un esqueleto virtual que sigue a sus músculos
   (2,5·par con 150 ms, como el Esqueleto de la interfaz) y al que nunca se le impone nada; y lo
   mismo para la mandíbula.

4. En los canales que cuentan en la lección se compara esa intención con el maestro:
   - acierto = 1 - el error medio (0-1): cuánto se parece;
   - ganancia = lo que el cerebro se acerca al maestro más que su postura de costumbre (la media de su
     propia intención en los últimos 10 s): positiva si se mueve hacia donde va el maestro, 0 si no
     hace nada, negativa si va al revés.  La ganancia decide el premio (premio.py).  El acierto solo
     no sirve: es alto cuando el maestro apenas pide nada (la comida justo delante), haga lo que
     haga el cerebro.
   - parte = ganancia total / lo que el maestro se aparta de la costumbre del cerebro: la parte del
     movimiento que el cerebro ya hace solo (1 todo, 0 nada).

5. α empieza en 1 (el maestro lleva el cuerpo).  Después de cada episodio, α = 1 - parte (media
   móvil, entre 0,2 y 1): el maestro pone lo que el cerebro aún no hace, y suelta el cuerpo a medida
   que el cerebro lo hace solo, como en DAgger.

La evaluación es la misma lección con α = 0, sin premio y con el aprendizaje parado: el cuerpo lo
mueve solo el cerebro, y se mide lo que hace.
"""
import math
import time

import numpy as np

from cerebro.genoma.salidas import SEGMENTOS

from .cinematica import LADOS
from .mundo import TIC_S
from .premio import Premio

DT_MS = 50
K_ESQ = 1.0 - math.exp(-DT_MS / 150.0)          # el Esqueleto de la interfaz
K_MAND = 1.0 - math.exp(-DT_MS / 100.0)         # la mandíbula (Boca)
K_GUIA = 1.0 - math.exp(-DT_MS / 100.0)         # suavizado de los objetivos del maestro
K_COSTUMBRE = 1.0 - math.exp(-DT_MS / 10000.0)  # la postura de costumbre del cerebro: su intención de los últimos 10 s
NOMBRES = [[f'{s}_{lado}' for s in SEGMENTOS] for lado in LADOS]


class Sesion:
    def __init__(self, cuerpo, mundo, rng, premio='dulce'):
        self.cu = cuerpo
        self.m = mundo
        self.rng = rng
        self.premio = Premio(premio, rng)
        self.qc = np.zeros((2, 10))             # intención propia del cerebro (esqueleto virtual)
        self.mand = 0.15
        self.cab_c = np.zeros(3)
        self.q_ejec = np.zeros((2, 10))
        self._g_q = np.full((2, 10), np.nan)
        self._g_cab = np.full(3, np.nan)
        self._g_boca = np.nan
        self.costumbre = None                    # (q, cabeza, mandíbula): la intención media reciente del cerebro

    # ---------------------------------------------------------------- intención del cerebro
    def _intencion(self, accion):
        art = accion['articulaciones']
        par = np.array([[art[n]['par'] for n in fila] for fila in NOMBRES])
        self.qc += K_ESQ * (np.clip(2.5 * par, -1.0, 1.0) - self.qc)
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

    # ---------------------------------------------------------------- un episodio
    def episodio(self, leccion, alfa, entrenar=True, registro_tics=None):
        """Vive una lección durante su duración.  Devuelve el resumen del episodio."""
        cu, m, c = self.cu, self.m, self.cu.c
        flags = (c.aprendizaje, c.estructural)
        if not entrenar:
            c.aprendizaje = c.estructural = False
        leccion.preparar()
        guion = leccion.inicio()
        self.premio.reiniciar()
        rel = leccion.relevantes
        n = int(round(leccion.duracion_s / TIC_S))
        suma_acierto, n_acierto, premios = 0.0, 0, 0
        suma_ganancia, suma_lejos, suma_ganado = 0.0, 0.0, 0.0
        da, vta = [], []
        t0 = time.time()
        self.q_ejec = m.cin.q.copy()
        self._g_q[:] = np.nan
        self._g_cab[:] = np.nan
        self._g_boca = np.nan
        try:
            for k in range(n):
                g = next(guion)
                self._suavizar(g)
                obs = m.observar()
                guiadas = ~np.isnan(self._g_q)
                q_imp = np.where(guiadas, alfa * np.nan_to_num(self._g_q) + (1.0 - alfa) * self.qc, 0.0)
                if guiadas.any():
                    art = {}
                    for l, s in zip(*np.nonzero(guiadas)):
                        art[NOMBRES[l][s]] = dict(angulo=round(float(q_imp[l, s]), 4),
                                                  velocidad=round(float((q_imp[l, s] - self.q_ejec[l, s]) / TIC_S), 4),
                                                  carga=round(float(np.clip(3.0 * (self.qc[l, s] - q_imp[l, s]), -1, 1)), 4))
                    obs['articulaciones'] = art
                if not math.isnan(self._g_boca):
                    cu.boca.apertura = alfa * self._g_boca + (1.0 - alfa) * self.mand
                if entrenar:
                    self.premio.observacion(obs)
                accion = cu.paso(obs)
                m.tras_accion(accion)
                self._intencion(accion)
                if self.costumbre is None:
                    self.costumbre = [self.qc.copy(), self.cab_c.copy(), self.mand]
                cq, cc, cm = self.costumbre
                propio = np.stack([cu.esqueleto.q[lado] for lado in LADOS])
                self.q_ejec = np.where(guiadas, q_imp, propio)
                guiada_c = ~np.isnan(self._g_cab)
                cab = np.where(guiada_c, alfa * np.nan_to_num(self._g_cab) + (1.0 - alfa) * self.cab_c, self.cab_c)
                andado = m.paso(self.q_ejec, cab)
                # la intención del cerebro frente al maestro, en lo que cuenta en la lección (errores 0-1)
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
                ganancia = None
                if e_cerebro:
                    ec, eh = np.array(e_cerebro, float), np.array(e_costumbre, float)
                    acierto = 1.0 - float(ec.mean())
                    ganancia = float((eh - ec).mean())
                    suma_acierto += acierto
                    suma_ganancia += ganancia
                    n_acierto += 1
                    suma_lejos += float(eh.sum())
                    suma_ganado += float((eh - ec).sum())
                if entrenar and self.premio.paso(ganancia):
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
        r = dict(leccion=leccion.nombre, alfa=round(alfa, 3), entrenar=entrenar,
                 acierto=round(suma_acierto / n_acierto, 4) if n_acierto else None,
                 ganancia=round(suma_ganancia / n_acierto, 5) if n_acierto else None,
                 parte=round(suma_ganado / suma_lejos, 4) if suma_lejos > 1e-9 else None,
                 premios=premios, segundos=round(n * TIC_S, 1), reloj_s=round(time.time() - t0, 1),
                 da_accumbens=round(float(np.mean(da)), 4) if da else None,
                 vta_hz=round(float(np.mean(vta)), 3) if vta else None)
        r.update({k: (round(v, 4) if isinstance(v, float) else v) for k, v in leccion.resultado().items()})
        return r
