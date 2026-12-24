# -*- coding: utf-8 -*-
"""
Capa 0 de la interfaz: los NERVIOS.

Es el contrato más bajo y el único que toca la red:

  * hacia dentro, una tasa de disparo (Hz) por cada neurona receptora
    (son fuentes de Poisson: no integran nada, el exterior fija su tasa);
  * hacia fuera, las espigas que ha disparado cada neurona efectora
    (motoneuronas, preganglionares autónomas y neuronas neuroendocrinas).

Aquí no hay física ni fisiología: solo qué neurona es cuál, dónde está dentro
de su lámina y cómo leerla o escribirla deprisa.  Los órganos de los sentidos
(sentidos.py) y los músculos y glándulas (efectores.py) se apoyan en esta capa.

Disposición de una población (la misma que usa el cableado, nucleo.crecer):
una lámina de `ancho` columnas por `alto` filas; la neurona s está en la
columna s // alto y la fila s % alto.  El eje principal (columnas) es el
topográfico: las proyecciones lo conservan.  En las poblaciones con grupos
cada grupo ocupa un tramo contiguo del eje principal.
"""
import numpy as np

from .. import nucleo as nk
from ..red import tasa_activa

HZ_MAX = 200.0          # tope de seguridad de la tasa de un receptor


class Haz:
    """Un nervio: una población de entrada o de salida con su disposición."""

    def __init__(self, red, i):
        p = red.pobs[i]
        self.nombre = p.nombre
        self.lado = p.hemisferio                  # I / D = lado del cuerpo; M = línea media
        self.ini = int(red.pop_ini[i])
        self.n = int(red.pop_n[i])
        self.fin = self.ini + self.n
        self.alto = int(red.pop_alto[i])
        self.doc = p.doc
        self.via = p.via
        gr = red.grupos.get(p.nombre, [])
        self.orden = [g for g, _, _ in gr]        # nombres de los grupos, en orden topográfico
        self.grupos = {g: (self.ini + a, self.ini + b) for g, a, b in gr}
        G = len(gr) or 1
        s = np.arange(self.n)
        ancho = (self.n + self.alto - 1) // self.alto
        self.ancho = ancho // G                   # columnas de cada grupo
        self.px = ((s // self.alto + 0.5) / ancho).astype(np.float32)     # eje principal de toda la población
        self.g = np.minimum((self.px * G).astype(np.int64), G - 1)        # índice del grupo de cada neurona
        self.x = (self.px * G - self.g).astype(np.float32)                # posición dentro del grupo
        self.y = ((s % self.alto + 0.5) / self.alto).astype(np.float32)   # eje secundario
        if red.pop_modo[i] == nk.M_FUENTE:
            self.base = float(p.extra.get('tasa_base', 2.0))              # tasa espontánea
            self.presinaptica = float(p.extra.get('presinaptica', 0.0))   # fibras Ib: parte de la fuerza propia que no pasa
            self.gamma = float(p.extra.get('gamma', 1.0))                 # husos: qué parte de su sensibilidad tienen con el músculo flojo
            self.entero = float(p.extra.get('entero', 1.0))               # retina: cuánto responde a que cambie la luz de todo el campo
            self.activa = float(p.extra.get('activa', tasa_activa(self.base)))   # tasa con estímulo intenso
            self.objetivo = self.base
        else:
            self.base = self.activa = 0.0
            self.objetivo = float(red.pp_obj[i])                          # tasa de reposo (objetivo homeostático)

    def tramo(self, grupo=None):
        """Rango global [ini, fin) de la población o de uno de sus grupos."""
        return (self.ini, self.fin) if grupo is None else self.grupos[grupo]

    def local(self, grupo=None):
        """Lo mismo, relativo al comienzo de la población."""
        a, b = self.tramo(grupo)
        return a - self.ini, b - self.ini

    def descripcion(self):
        d = dict(nombre=self.nombre, lado=self.lado, neuronas=self.n, alto=self.alto, ancho=self.ancho,
                 grupos=self.orden, via=self.via, doc=self.doc)
        if self.base:
            d.update(hz_base=self.base, hz_activa=self.activa)
        else:
            d.update(hz_reposo=self.objetivo)
        return d


class Nervios:
    """Acceso por neurona a los receptores y efectores de un `Cerebro`."""

    def __init__(self, cerebro):
        self.c = cerebro
        r = self.red = cerebro.red
        self.ent, self.sal = {}, {}
        for i, p in enumerate(r.pobs):
            if r.pop_modo[i] == nk.M_FUENTE:
                self.ent[p.nombre] = Haz(r, i)
            elif p.rol == 'salida':
                self.sal[p.nombre] = Haz(r, i)
        # canales de salida: un canal por grupo (o por población sin grupos)
        self.canales, self.canal_n, tramos = [], [], []
        for h in self.sal.values():
            for g in (h.orden or [None]):
                a, b = h.tramo(g)
                self.canales.append(h.nombre if g is None else f'{h.nombre}:{g}')
                self.canal_n.append(b - a)
                tramos.append(np.arange(a, b))
        self.canal_n = np.array(self.canal_n, np.float64)
        self.canal_idx = {n: k for k, n in enumerate(self.canales)}
        self._neuronas = np.concatenate(tramos)
        self._cortes = np.concatenate([[0], np.cumsum([len(t) for t in tramos])[:-1]])
        cerebro.vigilar(self._neuronas)                   # en la GPU, sus cuentas se bajan en cada ciclo
        self._previa = cerebro.cuentas(self._neuronas).copy()
        self.n_receptoras = int(sum(h.n for h in self.ent.values()))
        self.n_efectoras = int(len(self._neuronas))

    # ------------------------------------------------------------------ hacia dentro
    def fijar(self, nombre, hz, grupo=None):
        """Fija la tasa (Hz) de una población receptora o de uno de sus grupos.
        `hz` es un escalar o un vector con un valor por neurona."""
        a, b = self.ent[nombre].tramo(grupo)
        self.red.tasa_ent[a:b] = np.clip(hz, 0.0, HZ_MAX)

    def tasas(self, nombre, grupo=None):
        a, b = self.ent[nombre].tramo(grupo)
        return self.red.tasa_ent[a:b]

    def reposo(self, nombre=None):
        """Devuelve los receptores (todos o una población) a su tasa espontánea."""
        r = self.red
        if nombre is None:
            r.tasa_ent[:] = r.tasa_base
        else:
            h = self.ent[nombre]
            r.tasa_ent[h.ini:h.fin] = r.tasa_base[h.ini:h.fin]

    # ------------------------------------------------------------------ hacia fuera
    def leer(self):
        """Espigas de cada canal de salida desde la lectura anterior (vector alineado con `canales`)."""
        cu = self.c.cuentas(self._neuronas)
        d = np.add.reduceat((cu - self._previa).astype(np.float64), self._cortes)
        self._previa = cu
        return d

    def sincronizar(self):
        """Olvida las espigas anteriores (tras cargar un estado o saltar en el tiempo)."""
        self._previa = self.c.cuentas(self._neuronas).copy()

    # ------------------------------------------------------------------ descripción
    def manifiesto(self):
        return dict(neuronas=int(self.red.N), escala=float(self.red.escala), ciclo_ms=10,
                    receptoras=self.n_receptoras, efectoras=self.n_efectoras,
                    entradas=[h.descripcion() for h in self.ent.values()],
                    salidas=[h.descripcion() for h in self.sal.values()],
                    canales_de_salida=list(self.canales))
