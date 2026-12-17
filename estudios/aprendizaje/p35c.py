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
G = {p: np.arange(*r.rango(p)) for p in ('ent.gusto.D.ganglios', 'bul.deglucion.D.glu', 'bul.deglucion.I.glu', 'sal.faringe.D.ambiguo', 'sal.faringe.I.ambiguo', 'pon.trigemino.D.principal')}
c.vigilar(np.concatenate(list(G.values())))
print('umbral faringe', [ (cu.musculos.canales[k], round(float(cu.musculos.umbral[k]),2), round(float(cu.musculos.reposo[k]),2)) for k in range(len(cu.musculos.canales)) if 'faringe' in cu.musculos.canales[k]][:4])
def fase(nombre, seg, sab=None):
    if sab:
        cu.boca.contenido, cu.boca._en_boca = dict(sabores=sab, nutrientes=1.0, agua=0.0, volumen=0.1), 0.0
    c0 = {k: c.cuentas(v).sum() for k, v in G.items()}
    out = []
    for k in range(int(seg * 1000 / DT)):
        a = cu.paso(None)
        if (k + 1) % 4 == 0:
            c1 = {kk: c.cuentas(v).sum() for kk, v in G.items()}
            out.append(f"{cu.boca.faringe:.2f}[" + ' '.join(f'{(c1[kk]-c0[kk])/(G[kk].size*0.2):.0f}' for kk in G) + ']' + ('T' if a['boca']['tragado'] else ''))
            c0 = c1
        if sab and a['boca']['tragado']:
            break
    cu.boca.contenido = None
    print(nombre, ' '.join(out))
print('faringe[gusto gen_D gen_I amb_D amb_I trig] cada 200 ms')
for i in range(2):
    fase('reposo', 2.0); fase('dulce ', 3.0, {'dulce': 0.9}); fase('reposo', 2.0); fase('amargo', 3.0, {'amargo': 0.9})
