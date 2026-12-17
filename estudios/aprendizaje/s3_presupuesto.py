# -*- coding: utf-8 -*-
"""S3. De dónde sale la excitación de cada estación: ruido propio de la neurona frente a sinapsis.

Cada neurona recibe sucesos de fondo independientes (200 por segundo); el resto le llega por sinapsis.
La excitación por segundo de una neurona es  200·w_ruido·f  +  Σ ganancia·w·tasa_pre.  Lo que no llega por
sinapsis no puede llevar una señal de otra parte del cerebro, y lo que no llega por sinapsis plásticas no se
puede aprender."""
import numpy as np

from comun import cerebro, sinapsis, guardar, nk, REGLAS
from cerebro.red import RUIDO_P


def main():
    c = cerebro(hilos=1)
    r = c.red
    tasa = np.asarray(r.tasa, np.float64)
    estaciones = [('M1 capa 2/3', 'ctx.m1.I.L23_IT', None), ('M1 capa 5 IT', 'ctx.m1.I.L5_IT', None),
                  ('M1 capa 5 ET (salida)', 'ctx.m1.I.L5_ET', None),
                  ('putamen dMSN', 'gb.putamen.I.dMSN', None), ('putamen iMSN', 'gb.putamen.I.iMSN', None),
                  ('pálido interno', 'gb.gpi.I.GABA', None), ('tálamo VL', 'tal.vl.I.TC', None),
                  ('dopamina SNc', 'gb.snc.I.DA', None), ('dopamina ATV', 'gb.vta.I.DA', None),
                  ('motoneuronas hombro flexor D', 'sal.medular.D.motoneuronas', 'hombro_flexor'),
                  ('motoneuronas codo flexor D', 'sal.medular.D.motoneuronas', 'codo_flexor'),
                  ('motoneuronas (todas, D)', 'sal.medular.D.motoneuronas', None)]
    out = {}
    print(f'ruido de fondo: {1000 * RUIDO_P:.0f} sucesos/s por neurona, factor del adulto {c.ruido_f}')
    for etiqueta, nombre, grupo in estaciones:
        a, b = r.rango(nombre, grupo)
        T = r.idx[nombre]
        n = b - a
        ruido = 1000.0 * RUIDO_P * float(r.pp_rw[T]) * float(c.ruido_f)
        exc, inh = {}, {}
        por_regla = {}
        for q in range(r.n_proy):
            if int(r.pr_dst[q]) != T or r.pr_nsin[q] == 0:
                continue
            S = int(r.pr_src[q])
            clave, w, _ = sinapsis(c, q)
            s, j = clave // r.N + r.pop_ini[S], clave % r.N
            m = (j >= a) & (j < b)
            if not m.any():
                continue
            g = float((w[m] * float(r.pr_wmax[q]) * float(r.pr_gan[q]) * tasa[s[m]]).sum() / n)
            origen = r.nombres[S]
            if int(r.pr_canal[q]) == nk.C_EXC:
                exc[origen] = exc.get(origen, 0.0) + g
                regla = REGLAS[int(r.pr_regla[q])]
                por_regla[regla] = por_regla.get(regla, 0.0) + g
            else:
                inh[origen] = inh.get(origen, 0.0) + g
        sx = sum(exc.values())
        total = ruido + sx
        top = sorted(exc.items(), key=lambda kv: -kv[1])[:4]
        out[etiqueta] = dict(neuronas=int(n), tasa=float(tasa[a:b].mean()), ruido=ruido, sinapsis=sx,
                             fraccion_ruido=ruido / total if total else None,
                             por_regla={k: v / total for k, v in por_regla.items()},
                             mayores={k: v / total for k, v in top}, inhibicion=sum(inh.values()),
                             escala=float(r.esc[a:b].mean()), sesgo=float(r.ibias[a:b].mean()))
        print(f'\n{etiqueta} ({n} neuronas, {tasa[a:b].mean():.1f} Hz; escala {r.esc[a:b].mean():.2f}, sesgo {r.ibias[a:b].mean():+.2f})')
        print(f'  excitación por segundo: ruido propio {ruido:.2f} ({100 * ruido / total:.0f} %), sinapsis {sx:.2f} ({100 * sx / total:.0f} %); inhibición {sum(inh.values()):.2f}')
        print('  por regla: ' + ', '.join(f'{k} {100 * v / total:.0f} %' for k, v in sorted(por_regla.items(), key=lambda kv: -kv[1])))
        print('  mayores: ' + ', '.join(f'{k} {100 * v / total:.0f} %' for k, v in top))
    guardar('s3_presupuesto', out)


if __name__ == '__main__':
    main()
