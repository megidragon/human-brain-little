# -*- coding: utf-8 -*-
"""Medidas de marcha del maestro en la lección `andar` con un alumno perfecto (sin cerebro), como referencia de lo
que es una marcha dirigida en este mundo.  No entrena ni escribe nada.

    python docs/coordinacion/claude/maestro_marcha.py
"""
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from entrenamiento.mundo import TIC_S, Mundo  # noqa: E402
from estudios.aprendizaje.medidas_marcha import clasificar, medir, por_ventanas  # noqa: E402
from pruebas.prueba_entrenamiento import alumno_perfecto  # noqa: E402

for semilla in (0, 1):
    m = Mundo(1)
    reg, paso = [], m.paso

    def con_registro(q, cabeza):
        if not reg:
            reg.append((0.0, m.pos[0], m.pos[2], m.yaw))
        andado = paso(q, cabeza)
        reg.append((len(reg) * TIC_S, m.pos[0], m.pos[2], m.yaw))
        return andado
    m.paso = con_registro
    r = alumno_perfecto(m, 'andar', semilla)
    t, x, z, rumbo = np.array(reg).T
    a = medir(t, x, z, rumbo, giro_max_grados_s=160.0)
    print(f"situación {semilla}: la lección cuenta {r['metros']:.1f} m en {a['duracion_s']:.0f} s; longitud {a['longitud_m']:.1f} m, "
          f"desplazamiento {a['desplazamiento_m']:.1f} m, avance por el rumbo {a['avance_rumbo_m']:+.1f} m (atrás {a['atras_m']:.2f}), "
          f"giro neto {a['giro_neto_grados']:+.0f}° y acumulado {a['giro_acumulado_grados']:.0f}°, rectitud {a['rectitud']:.2f} -> {clasificar(a)}")
    for v in por_ventanas(t, x, z, rumbo, 10.0):
        print(f"    {v['desde_s']:3.0f} s  longitud {v['longitud_m']:4.1f} m  desplazamiento {v['desplazamiento_m']:4.1f} m  rectitud {v['rectitud']:.2f}  "
              f"giro {v['giro_neto_grados']:+5.0f}° / {v['giro_acumulado_grados']:4.0f}°  {v['clase']}")
