# -*- coding: utf-8 -*-
"""P124. ¿Cuánto tarda en volver el error?  El lazo de una microzona, de la Purkinje a su propia fibra trepadora.

El maestro sujeta el brazo derecho en una postura que no cambia y, sin aprender nada, cada poco se les da un empujón de corriente de 100 ms
a las Purkinje del flexor de una articulación y el contrario a las de su extensor (y al revés en el siguiente).  Se apunta cómo pasa el
empujón por cada eslabón (núcleo, rojo, premotora, motoneurona), cuándo se nota en lo que quiere hacer el brazo y cuándo en la oliva.

  pico       ms desde que empieza el empujón hasta donde más se nota
  retraso    lo que tarda ese eslabón, para un vaivén de tantos hercios, contado desde la Purkinje (de la fase de su respuesta)
  ganancia   Hz de ese eslabón (o recorrido de la articulación) por cada Hz de la Purkinje, a ese ritmo

La fibra paralela que se corrige tiene que ser la que mandaba cuando se hizo el error: la regla empareja cada espiga suya con la
trepadora que llega unos `plazo` - 48 ms después (cerebelo.py, nucleo.L_CB).  Si el error tarda más, la corrección llega a
destiempo: a un cuarto de vuelta no corrige nada y, pasado ese cuarto, agranda el error.  Imprime ese desfase para varios plazos.

    PLANTILLA=... CEREBRO_GUIA=... ESCALA=0.1 DISPOSITIVO=gpu python p124_lazo.py [segs=hombro,codo,dedos_mano] [seg=120] [corriente=4]
        [fijo=0.2,-0.4] [cada=1.0] [vias=...] [golgi=F]
"""
import sys

import numpy as np

from p38_imitacion import preparar
from p113_aprende import CLAVE, escala_vias
from p120_ruido import ESLABONES, Fija, agrupa

from cerebro.genoma.salidas import SEGMENTOS                    # noqa: E402
from cerebro.simulador import CICLO                             # noqa: E402
from entrenamiento.lecciones import LECCIONES                   # noqa: E402

LARGO = 90                                                      # ciclos que se miran después de cada empujón


def fase(h, f):
    """Transformada de una respuesta apuntada cada 10 ms, a f hercios."""
    t = (np.arange(len(h)) + 0.5) * CICLO * 1e-3
    return (h * np.exp(-2j * np.pi * f * t)).sum()


def main(op):
    segs = op.get('segs', 'hombro,codo,dedos_mano').split(',')
    LECCIONES['fija'], CLAVE['fija'] = Fija, 'movidos_por_minuto'
    Fija.FIJO = tuple(float(x) for x in op.get('fijo', '0.2,-0.4').split(','))
    cu, s = preparar('')
    c, r = cu.c, cu.c.red
    s.rng = np.random.default_rng(101)
    escala_vias(c, op.get('vias'))
    c._golgi = c._golgi * float(op.get('golgi', 1))
    donde, grupo, tam = agrupa(r, segs)
    n_g, LADO = len(tam), 1
    I, cada = float(op.get('corriente', 4)), int(round(float(op.get('cada', 1.0)) * 1000 / CICLO))
    c.al_dia('ibias')
    quieto = r.ibias.copy()
    rng = np.random.default_rng(7)
    cuentas, Q, pulsos = [], [], []

    class Empuja:
        """Apunta las espigas de cada ciclo y, cada `cada` ciclos, da un empujón."""
        def muestra(self):
            t = c.t
            sls = [(t - CICLO + k) & (r.r_anillo - 1) for k in range(CICLO)]
            if c.gpu is not None:
                c.gpu.anillo_reciente(sls)
            x = np.zeros(n_g)
            for sl in sls:
                g = donde[r.anillo[sl, :r.anillo_off[sl, -1]]]
                x += np.bincount(g[g >= 0], minlength=n_g)
            k = len(cuentas)
            cuentas.append(x)
            Q.append(s.qc[LADO, [SEGMENTOS.index(x) for x in segs]].copy())
            if k % cada in (0, 10):
                r.ibias[:] = quieto
                if k % cada == 0:
                    j, signo = len(pulsos) % len(segs), rng.choice([-1.0, 1.0])
                    pulsos.append((k + 1, j, signo))
                    r.ibias[donde[:len(quieto)] == grupo['Purkinje', LADO, j, 0]] += signo * I
                    r.ibias[donde[:len(quieto)] == grupo['Purkinje', LADO, j, 1]] -= signo * I
                c.a_la_tarjeta('ibias')
    ap = Empuja()
    c.registros.append(ap)
    for ep in range(int(round(float(op.get('seg', 120)) / 12.0))):
        lec = LECCIONES['fija'](s.m, np.random.default_rng(700 + ep))
        lec.duracion_s = 12.0
        s.episodio(lec, 1.0, entrenar=False)
    c.registros.remove(ap)
    X, Q = np.array(cuentas) / tam / (CICLO * 1e-3), np.array(Q)
    for j, seg in enumerate(segs):
        ks = [(k, sg) for k, jj, sg in pulsos if jj == j and k + LARGO < len(X)]
        res = {}
        for nombre, *_ in ESLABONES:
            if (nombre, LADO, j, 0) in grupo:
                y = X[:, grupo[nombre, LADO, j, 0]] - X[:, grupo[nombre, LADO, j, 1]]
                res[nombre] = np.mean([sg * (y[k:k + LARGO] - y[max(0, k - 20):k].mean()) for k, sg in ks], 0) / 2
        res['intención'] = np.mean([sg * (Q[k:k + LARGO, j] - Q[max(0, k - 20):k, j].mean()) for k, sg in ks], 0)
        print(f'== {seg}: {len(ks)} empujones; Hz de la Purkinje {X[:, grupo["Purkinje", LADO, j, 0]].mean():.0f}, el empujón los cambia {res["Purkinje"][:10].mean():+.1f}')
        print(f"  {'eslabón':<12} {'pico':>12} " + ' '.join(f'{f:>5.1f} Hz: retraso ganancia' for f in (0.6, 1.2, 2.4)))
        for nombre, h in res.items():
            suave = np.convolve(h, np.ones(5) / 5, 'same')
            i = int(np.argmax(np.abs(suave)))
            linea = f'  {nombre:<12} {suave[i]:+6.2f} {i * CICLO:4d} ms'
            for f in (0.6, 1.2, 2.4):
                H = fase(h, f) / fase(res['Purkinje'], f)
                sg = 1.0 if nombre in ('Purkinje',) else -1.0           # la Purkinje frena: lo de detrás baja cuando ella sube
                ang = -np.angle(sg * H)
                ang += 2 * np.pi if ang < -np.pi / 2 else 0.0            # un eslabón no va delante del anterior más que un poco
                linea += f'      {ang / (2 * np.pi * f) * 1000:6.0f} ms {abs(H):8.3f}'
            print(linea)
        for plazo in (80, 150, 200, 250, 300, 350, 400):
            linea = f'  plazo {plazo:3d}: '
            for f in (0.6, 1.2, 2.4):
                H = -fase(res['intención'], f) / fase(res['Purkinje'], f)
                ang = -np.angle(H)
                ang += 2 * np.pi if ang < -np.pi / 2 else 0.0
                w = 2 * np.pi * f
                d = ang + w * 0.02 - (w * plazo * 1e-3 - np.arctan(w * 0.05))        # 20 ms: del tendón a la trepadora
                d = (d + np.pi) % (2 * np.pi) - np.pi
                linea += f'   {f:.1f} Hz {np.degrees(d):+5.0f}°'
            print(linea)


if __name__ == '__main__':
    main(dict(a.split('=', 1) for a in sys.argv[1:]))
