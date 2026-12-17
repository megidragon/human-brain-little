import os, sys
import numpy as np
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, RAIZ)
from cerebro.interfaz import Cuerpo
from cerebro.interfaz.__main__ import cerebro_adulto
DT = 50.0
c = cerebro_adulto(carpeta=sys.argv[1], dispositivo='gpu', verbose=False, hilos=4)
r = c.red
cu = Cuerpo(c, dt_ms=DT, fisiologia=False, deglucion='voluntaria')
G = {p: np.arange(*r.rango(p)) for p in ('ent.dolor.D.cuerpo', 'med.asta.D.flexora', 'sal.medular.D.motoneuronas')}
c.vigilar(np.concatenate(list(G.values())))
def tramo(seg, obs=None):
    c0 = {k: c.cuentas(v).copy() for k, v in G.items()}
    for _ in range(int(seg * 1000 / DT)):
        cu.paso(obs)
    return {k: (c.cuentas(v) - c0[k]) / seg for k, v in G.items()}
tramo(2.0)
a = tramo(4.0)
b = tramo(4.0, {'dolor': [{'parte': 'mano', 'lado': 'D', 'intensidad': 1.0, 'radio': 1.0}]})
np.set_printoptions(precision=1, linewidth=250, suppress=True)
for k in G:
    print(k); print(' reposo', a[k]); print(' dolor ', b[k])
print(r.grupos['sal.medular.D.motoneuronas'][:20])
