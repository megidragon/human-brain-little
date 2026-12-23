# -*- coding: utf-8 -*-
"""Cuándo ayuda el maestro."""


class Ayuda:
    """Cuánto lleva el maestro el cuerpo en cada momento (α), cuando deja que el alumno lo intente y solo ayuda si se equivoca.

    El alumno va solo.  Cuando lleva `espera` segundos con algo de lo que se aprende a más de `umbral` de donde lo querría el maestro
    (1 es media articulación), este coge el cuerpo tal como está, lo lleva a su sitio y lo suelta al cabo de `lleva` segundos.

    Con el cuerpo llevado siempre del todo, la postura del alumno es en todo momento la que pide el maestro (correlación 1,00:
    estudios/aprendizaje/p123_lectura.py), y lo primero que se aprende es a querer la postura en la que ya se está: al soltarlo, se queda
    donde está o agranda lo que tiembla.  Aquí se practica desde las posturas a las que el alumno llega por su cuenta, que son desde las que
    tendrá que saber volver."""

    def __init__(self, umbral=0.25, espera=0.3, lleva=0.5, dt=0.05):
        self.umbral, self.espera, self.lleva, self.dt = umbral, espera, lleva, dt
        self.reiniciar()

    def reiniciar(self):
        self.soltar()
        self.veces, self.ayudado, self.tics = 0, 0, 0

    def soltar(self):
        """El cuerpo vuelve a estar en el punto de partida: nadie lo lleva, y todavía no ha hecho nada mal."""
        self.mal, self.queda = 0.0, 0.0

    def paso(self, lejos):
        """`lejos`: lo que más se aparta el alumno de lo que pide el maestro.  Devuelve (α, si acaba de cogerlo)."""
        self.tics += 1
        if self.queda > 0:
            self.queda -= self.dt
            self.ayudado += 1
            return 1.0, False
        self.mal = self.mal + self.dt if lejos > self.umbral else 0.0
        if self.mal < self.espera:
            return 0.0, False
        self.mal, self.queda = 0.0, self.lleva
        self.veces += 1
        self.ayudado += 1
        return 1.0, True
