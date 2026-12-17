# -*- coding: utf-8 -*-
"""
Sueño y vigilia: lo que el resto de la red lee del estado del interruptor.

El interruptor es de neuronas (cerebro/genoma/subcortical.py, «flip-flop sueño-vigilia»): el núcleo
preóptico ventrolateral (VLPO) y los sistemas activadores se inhiben mutuamente, y gana el lado al que
empujan sus entradas (Saper y otros 2010).  Este módulo añade lo que esas neuronas no hacen solas:

1. LA VIGILIA QUE SE LEE.  Dos índices entre 0 y 1, del tono de los moduladores en todo el encéfalo:
   - `vigilia`, despierto o dormido, del de noradrenalina.  El locus coeruleus dispara sobre todo despierto,
     menos en el sueño de ondas lentas y casi nada en el paradójico (Aston-Jones y Bloom 1981).  De él
     depende que la presión de sueño suba o baje (2).
   - `alerta`, la vigilia activa, del de noradrenalina e histamina: el tuberomamilar calla ya al
     adormecerse, antes de dormirse (Takahashi, Lin y Sakai 2006).  Abre la corrección hacia arriba de la
     homeostasis (3).
   Con un solo índice, el de noradrenalina e histamina, el cerebro adormilado contaba como dormido: pasaba
   horas así, con los ojos abiertos y moviéndose, sin que la presión de sueño subiera lo bastante para
   dormirse del todo.
2. LA PRESIÓN DE SUEÑO, el proceso S del modelo de dos procesos (Borbély 1982).  Sube despierto y baja
   dormido, en horas del reloj del cuerpo (`Cerebro.compresion_lenta`), y llega como adenosina, que frena
   a los sistemas activadores (receptores A1) y excita al VLPO (A2A).  La adenosina del prosencéfalo basal
   sube con la vigilia y baja con el sueño (Porkka-Heiskanen y otros 1997).  Solo con cuerpo: sin él la
   adenosina sigue a la actividad de la corteza con su constante de 20 s (cerebro/genoma/quimica.py).
   Con cuerpo, la marca la presión: la que seguía a la corteza bajaba en cuanto la corteza se callaba al
   dormirse, y despertaba a la red a los pocos segundos.  La adenosina hace aquí de mensajera de toda la
   presión de sueño, y va de la mitad de su nivel tónico (descansado) a cuatro veces (agotado): más que la
   medida (el doble tras seis horas sin dormir), porque es la única que empuja al interruptor del modelo.
3. LA HOMEOSTASIS SEGÚN EL ESTADO.  La corrección hacia arriba (subir la excitabilidad de las neuronas
   que disparan por debajo de su objetivo) actúa en la vigilia activa, en proporción a `alerta`: en la
   corteza visual de la rata se da «durante los periodos de vigilia activa» y no en el sueño (Hengen y
   otros 2016).  Adormilado, ya no devuelve a su tasa a la corteza que se va callando: con ella, la red,
   cuya homeostasis tarda un minuto, compensaba en minutos la falta de moduladores y no llegaba a dormirse.
   La corrección hacia abajo actúa siempre: se mide en el sueño (Torrado Pacheco y otros 2021), y sin ella
   despierto el ruido de la tasa que mide hacía de trinquete y la red subía sin parar.  Los núcleos del
   propio interruptor no tienen homeostasis en el adulto (cerebro/genoma/subcortical.py).

Solo actúa en el adulto: el desarrollo no cambia.
"""
import math

TAU_VIGILIA_MS = 2000.0  # suavizado de los índices de vigilia y de alerta
TONO_DORMIDO = 0.35      # tono (1 = tónico) por debajo del cual un índice vale 0 («dormido»)
TONO_DESPIERTO = 0.75    # y por encima del cual vale 1 («despierto»)

# Proceso S, en horas del reloj del cuerpo, y la adenosina que marca.  Dormido baja como en el adulto (4,2 h;
# Daan, Beersma y Borbély 1984).  Despierto sube mucho más deprisa que en él (18,2 h): valor elegido, para
# que despierto aguante una hora o dos, como el recién nacido.  Sube y baja en proporción a `vigilia`, que
# dormido no llega a 0 (el locus coeruleus sigue disparando algo en el sueño de ondas lentas): la presión se
# queda entonces cerca del umbral del sueño, y eso lo sostiene.  En un día de Minecraft simulado, Ana y Beto
# durmieron casi toda la noche y buena parte del día (docs/ARQUITECTURA.md, «Sueño y vigilia»).  Con la
# presión todo o nada, subiendo despierto y bajando dormido, caía enseguida por debajo del umbral y el sueño
# se rompía en tramos de minutos.
TAU_SUBE_H = 2.0
TAU_BAJA_H = 4.2
ADO_DESCANSADO = 0.5     # adenosina (en niveles tónicos) con la presión a 0
ADO_AGOTADO = 4.0        # y con la presión a 1
# la de un cerebro que estrena cuerpo: la que da la adenosina tónica, con la que creció la red
PRESION_TONICA = (1.0 - ADO_DESCANSADO) / (ADO_AGOTADO - ADO_DESCANSADO)


def _indice(tono):
    return min(1.0, max(0.0, (tono - TONO_DORMIDO) / (TONO_DESPIERTO - TONO_DORMIDO)))


class Sueno:
    def __init__(self, c):
        self.c = c
        self.vigilia = 1.0        # despierto (1) o dormido (0): del tono de noradrenalina
        self.alerta = 1.0         # vigilia activa: del de noradrenalina e histamina
        self.presion = PRESION_TONICA
        self.fija = None          # presión fijada desde fuera (pruebas y experimentos): no sube ni baja
        self._na, self._his = c.q.s_idx['NA'], c.q.s_idx['HIS']

    @property
    def activo(self):
        """La presión de sueño corre en el adulto con cuerpo (el que fija el reloj lento)."""
        return self.c.fase == 'adulto' and self.c.compresion_lenta > 1.0

    def tono(self, s=None):
        """Nivel medio de una sustancia (por omisión, la noradrenalina) en el encéfalo (1 = tónico)."""
        q = self.c.q
        s = self._na if s is None else s
        h = q.C0[s] > 0
        return float((q.C[s][h] / q.C0[s][h]).mean()) if h.any() else 1.0

    def nivel_adenosina(self):
        return ADO_DESCANSADO + (ADO_AGOTADO - ADO_DESCANSADO) * self.presion

    def paso(self, dt_ms):
        c = self.c
        if c.fase != 'adulto':
            return
        na, his = self.tono(self._na), self.tono(self._his)
        k = 1.0 - math.exp(-dt_ms / TAU_VIGILIA_MS)
        self.vigilia += (_indice(na) - self.vigilia) * k
        self.alerta += (_indice(0.5 * (na + his)) - self.alerta) * k
        if not self.activo:
            c.q.ado_lento = None
            return
        if self.fija is not None:
            self.presion = float(self.fija)
        else:
            h = dt_ms * 1e-3 * c.compresion_lenta / 3600.0
            s, w = self.presion, self.vigilia
            s += h * (w * (1.0 - s) / TAU_SUBE_H - (1.0 - w) * s / TAU_BAJA_H)
            self.presion = min(1.0, max(0.0, s))
        c.q.ado_lento = self.nivel_adenosina()

    def compuertas(self):
        """(f_sube, f_baja): cuánto actúa la homeostasis hacia arriba y hacia abajo."""
        if self.c.fase != 'adulto':
            return 1.0, 1.0
        return self.alerta, 1.0

    def estado(self):
        return dict(vigilia=round(self.vigilia, 6), alerta=round(self.alerta, 6), presion=round(self.presion, 6))

    def restaurar(self, d):
        self.vigilia = float(d.get('vigilia', 1.0))
        self.alerta = float(d.get('alerta', self.vigilia))
        self.presion = float(d.get('presion', PRESION_TONICA))
