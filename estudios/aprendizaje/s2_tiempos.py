# -*- coding: utf-8 -*-
"""S2. Escalas de tiempo que salen de las fórmulas del código, sin simular.

- STDP: con disparos sin correlación, w tiende a w* = wmax·lp/(lp+ld) con una constante de tiempo
  1 / (eta · plast · (lp+ld por espiga pre) · tasa pre).
- Recambio: vida media de una sinapsis plástica según su peso y el reloj lento.
- Homeostasis: cuánto corrige por segundo."""
import math

import numpy as np

from comun import cerebro, sinapsis, guardar, nk, REGLAS
from cerebro.simulador import VIDA_DEBIL_S, K_ESTABLE


def main():
    c = cerebro(hilos=1)
    r = c.red
    out = {}
    L = nk.L_STDP
    tp, tm, am = 17.0, 34.0, 0.55
    # integral de las ventanas (ms): post de 1 a L-1 ms después de la pre; post de 0 a 63-L+... antes
    lp = sum(math.exp(-rel / tp) for rel in range(1, L))
    ld = sum(am * math.exp(rel / tm) for rel in range(-(63 - (L - 1)), 1))
    out['ventana'] = dict(lp_ms=lp, ld_ms=ld, w_equilibrio=lp / (lp + ld))
    print(f'ventana STDP: potenciación {lp:.1f} ms, depresión {ld:.1f} ms -> equilibrio sin correlación w/wmax = {lp / (lp + ld):.2f}')
    tasa = r.tasa
    fam = {}
    for q in range(r.n_proy):
        if r.pr_regla[q] != nk.R_STDP or r.pr_nsin[q] == 0:
            continue
        S, T = int(r.pr_src[q]), int(r.pr_dst[q])
        if r.pop_modo[S] != nk.M_DIN or r.pop_modo[T] != nk.M_DIN:
            continue
        clave, w, _ = sinapsis(c, q)
        s, j = clave // r.N + r.pop_ini[S], clave % r.N
        k = float(r.pr_eta0[q]) * (lp + ld) * 1e-3 * tasa[j] * tasa[s]          # por segundo, con plast = 1
        d = r.nombres[T]
        f = 'corteza' if d.startswith('ctx.') else ('motoneuronas' if d.startswith('sal.') else
                                                     ('hipocampo' if d.startswith('hip.') else 'resto'))
        fam.setdefault(f, []).append(k)
    out['stdp_tau_s'] = {}
    for f, ks in fam.items():
        k = np.concatenate(ks)
        k = k[k > 0]
        tau = 1.0 / k
        out['stdp_tau_s'][f] = dict(sinapsis=int(k.size), mediana_plast1=float(np.median(tau)),
                                    p10=float(np.percentile(tau, 10)), p90=float(np.percentile(tau, 90)))
        print(f'STDP {f:13s}: constante de tiempo de la relajación, mediana {np.median(tau):7.0f} s con plasticidad ×1 '
              f'({np.median(tau) / 2:.0f} s con ×2); p10 {np.percentile(tau, 10):.0f} s, p90 {np.percentile(tau, 90):.0f} s')
    # recambio
    out['recambio'] = {}
    for comp in (72.0, 18.0, 1.0):
        fila = {}
        for u in (0.0, 0.1, 0.2, 0.5, 1.0):
            vida = VIDA_DEBIL_S / comp * math.exp(K_ESTABLE * u)
            fila[str(u)] = vida / 60.0
        out['recambio'][str(comp)] = fila
        print(f'recambio con reloj ×{comp:g}: vida media (min de red) según u = (w-w0)/(wmax-w0):',
              {k: round(v, 1) for k, v in fila.items()})
    # homeostasis
    cfg = c.cfg
    por_s = 1000.0 / cfg['T_HOMEO']
    out['homeostasis'] = dict(eta_e=cfg['eta_e'], eta_i=cfg['eta_i'], T_ms=cfg['T_HOMEO'], alfa=cfg['alfa'],
                              escala_por_s_con_error_1=cfg['eta_e'] * por_s, sesgo_por_s_con_error_1=cfg['eta_i'] * por_s)
    print(f"homeostasis: con la tasa al doble del objetivo, la escala baja un {100 * (1 - math.exp(-cfg['eta_e'] * por_s)):.1f} % por segundo "
          f"(a la mitad en {math.log(2) / (cfg['eta_e'] * por_s):.0f} s); el sesgo intrínseco cambia {cfg['eta_i'] * por_s:.2f} por segundo")
    guardar('s2_tiempos', out)


if __name__ == '__main__':
    main()
