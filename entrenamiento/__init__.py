# -*- coding: utf-8 -*-
"""
Entrenamiento por imitación: un proceso aparte, sin Minecraft ni los bots del servidor.

Un maestro (un piloto automático) hace las cosas con el mismo cuerpo que el cerebro, en un mundo de
entrenamiento que reproduce el del mod.  El cerebro recibe todo lo que llega a ese cuerpo.  Cuando
lo que manda se parece a lo que hace el maestro, le llega un premio por un sentido (una gota dulce).
El maestro va soltando el cuerpo a medida que el cerebro lo hace solo.

Ver docs/ENTRENAMIENTO.md y `python -m entrenamiento --help`.
"""
