# -*- coding: utf-8 -*-
"""Análisis de las grabaciones de m1_cadena_operante.py: señal, traza, causa del movimiento y pesos."""
import os
import sys

import numpy as np

from comun import DATOS, guardar


def cargar(nombre):
    z = np.load(os.path.join(DATOS, nombre + '.npz'), allow_pickle=False)
    cols = [str(x) for x in z['cols']]
    return z['X'], {n: i for i, n in enumerate(cols)}, float(z['dt_ms'])


def eta(x, ev, antes, despues):
    """Media alrededor de los sucesos `ev` (índices): matriz sucesos x tiempo."""
    ok = ev[(ev >= antes) & (ev < x.size - despues)]
    return np.stack([x[e - antes:e + despues] for e in ok]) if ok.size else np.zeros((0, antes + despues))


def main():
    out = {}
    Xc, col, dt = cargar('m1_contingente')
    Xn, _, _ = cargar('m1_nada')
    s = 1000.0 / dt                      # tics por segundo
    A, D = int(3 * s), int(5 * s)
    t_eje = (np.arange(-A, D) / s)
    gotas = np.nonzero(Xc[:, col['gota']] > 0)[0]
    n_g = gotas.size
    rng = np.random.default_rng(0)
    azar_n = rng.integers(A, Xn.shape[0] - D, 400)
    print(f'contingente: {Xc.shape[0] / s / 60:.0f} min, {n_g} gotas ({n_g / (Xc.shape[0] / s / 60):.1f}/min)')
    out['gotas'] = int(n_g)

    # ---------------- A. la señal de enseñanza
    print('\nA. Señal de dopamina (d = desviación respecto de lo esperado)')
    out['senal'] = {}
    for k in ('putamen_I', 'putamen_D', 'accumbens_I'):
        d = Xc[:, col[f'd_{k}']]
        m = eta(d, gotas, A, D)
        med = m.mean(0)
        pico = int(np.argmax(med))
        dn = Xn[:, col[f'd_{k}']]
        fuera = np.ones(d.size, bool)
        for g in gotas:
            fuera[max(0, g - int(0.5 * s)):g + int(3 * s)] = False
        # integral de d en los 2 s que siguen a la gota, frente a ventanas al azar sin gotas
        w2 = int(2 * s)
        integ = np.array([d[g:g + w2].sum() / s for g in gotas if g + w2 < d.size])
        integ_n = np.array([dn[a:a + w2].sum() / s for a in azar_n])
        r = dict(pico=float(med[pico]), t_pico_s=float(t_eje[pico]), antes=float(med[:A - int(0.5 * s)].mean()),
                 desv_sin_premio=float(dn.std()), media_sin_premio=float(dn.mean()),
                 desv_entre_gotas=float(d[fuera].std()) if fuera.any() else None,
                 media_con_premio=float(d.mean()),
                 integral_2s_gota=[float(integ.mean()), float(integ.std())],
                 integral_2s_azar=[float(integ_n.mean()), float(integ_n.std())],
                 curva=[round(float(v), 4) for v in med[::2]])
        out['senal'][k] = r
        print(f"  {k}: pico {r['pico']:+.3f} a {r['t_pico_s']:+.2f} s; nivel previo {r['antes']:+.3f}; "
              f"desviación típica sin premio {r['desv_sin_premio']:.3f}; media con premio {r['media_con_premio']:+.4f}; "
              f"∫2s tras gota {integ.mean():+.3f}±{integ.std():.3f}, al azar sin premio {integ_n.mean():+.3f}±{integ_n.std():.3f}")
    da = Xc[:, col['DA_putamen_I']]
    print(f"  dopamina del putamen I (1 = tónica): media con premio {da.mean():.3f}, sin premio {Xn[:, col['DA_putamen_I']].mean():.3f}")
    for k in ('vta_I', 'snc_I'):
        m = eta(Xc[:, col[f'hz_{k}']], gotas, A, D).mean(0)
        print(f"  {k}: {m[:A - 10].mean():.2f} Hz antes -> pico {m.max():.2f} Hz a {t_eje[int(np.argmax(m))]:+.2f} s; media {Xc[:, col[f'hz_{k}']].mean():.2f} "
              f"(sin premio {Xn[:, col[f'hz_{k}']].mean():.2f})")
        out['senal'][k] = dict(antes=float(m[:A - 10].mean()), pico=float(m.max()), media=float(Xc[:, col[f'hz_{k}']].mean()),
                               media_sin_premio=float(Xn[:, col[f'hz_{k}']].mean()))

    # ---------------- B. la traza: ¿están marcadas las sinapsis cuando llega la dopamina?
    print('\nB. Traza de elegibilidad de corteza -> putamen (media por sinapsis)')
    out['traza'] = {}
    for k in ('d1_I', 'd2_I', 'd1_D', 'd2_D'):
        e, ea = Xc[:, col[f'e_{k}']], Xc[:, col[f'eabs_{k}']]
        m, ma = eta(e, gotas, A, D).mean(0), eta(ea, gotas, A, D).mean(0)
        f = Xc[:, col[f'fda_{k}']]
        # impulso de aprendizaje: suma de f·e (lo que consolidar aplica cada 50 ms, por sinapsis media)
        imp = f * e
        w2 = int(2 * s)
        tras = np.array([imp[g:g + w2].sum() for g in gotas if g + w2 < imp.size])
        fn, en = Xn[:, col[f'fda_{k}']], Xn[:, col[f'e_{k}']]
        impn = fn * en
        tras_n = np.array([impn[a:a + w2].sum() for a in azar_n])
        r = dict(e_media=float(e.mean()), e_en_gota=float(m[A]), e_1s_antes=float(m[A - int(s)]), e_1s_despues=float(m[A + int(s)]),
                 eabs_media=float(ea.mean()), eabs_en_gota=float(ma[A]),
                 e_sin_premio=float(en.mean()), eabs_sin_premio=float(Xn[:, col[f'eabs_{k}']].mean()),
                 impulso_2s_gota=[float(tras.mean()), float(tras.std())], impulso_2s_azar=[float(tras_n.mean()), float(tras_n.std())],
                 impulso_total_con=float(imp.sum()), impulso_total_sin=float(impn.sum()),
                 impulso_por_min_con=float(imp.sum() / (imp.size / s / 60)), impulso_por_min_sin=float(impn.sum() / (impn.size / s / 60)),
                 w_ini=float(Xc[:20, col[f'w_{k}']].mean()), w_fin=float(Xc[-20:, col[f'w_{k}']].mean()),
                 w_ini_sin=float(Xn[:20, col[f'w_{k}']].mean()), w_fin_sin=float(Xn[-20:, col[f'w_{k}']].mean()),
                 curva_e=[round(float(v), 4) for v in m[::2]])
        out['traza'][k] = r
        print(f"  {k}: e media {r['e_media']:+.4f} (|e| {r['eabs_media']:.4f}); en la gota {r['e_en_gota']:+.4f} (|e| {r['eabs_en_gota']:.4f}); "
              f"1 s antes {r['e_1s_antes']:+.4f}; sin premio {r['e_sin_premio']:+.4f}")
        print(f"       impulso f·e en 2 s tras gota {tras.mean():+.2e}±{tras.std():.1e}; al azar sin premio {tras_n.mean():+.2e}±{tras_n.std():.1e}; "
              f"por minuto con premio {r['impulso_por_min_con']:+.2e}, sin {r['impulso_por_min_sin']:+.2e}")
        print(f"       peso medio w/wmax: con premio {r['w_ini']:.4f} -> {r['w_fin']:.4f}; sin premio {r['w_ini_sin']:.4f} -> {r['w_fin_sin']:.4f}")

    # ---------------- C. qué precede al movimiento premiado
    print('\nC. Actividad alrededor del cruce del listón por la mano derecha (z de la media de los sucesos)')
    out['causa'] = {}
    A2, D2 = int(2 * s), int(1 * s)
    te = np.arange(-A2, D2) / s
    est = ['moto_hombro_flexor_D', 'moto_codo_flexor_D', 'moto_hombro_extensor_D', 'moto_hombro_flexor_I',
           'm1_et_brazo_I', 'm1_et_I', 'm1_it_I', 'vl_I', 'gpi_I', 'put_d1_I', 'put_d2_I',
           'm1_et_D', 'put_d1_D', 'gpi_D']
    for k in est:
        x = Xc[:, col[f'hz_{k}']]
        m = eta(x, gotas, A2, D2)
        med = m.mean(0)
        ee = x.std() / np.sqrt(max(1, m.shape[0]))
        z = (med - x.mean()) / ee
        # ventanas: -2..-1 s, -1..-0.5, -0.5..-0.2, -0.2..0, 0..0.3
        def v(a, b):
            i0, i1 = A2 + int(a * s), A2 + int(b * s)
            zz = (med[i0:i1].mean() - x.mean()) / (x.std() / np.sqrt(max(1, m.shape[0] * (i1 - i0))))
            return round(float(med[i0:i1].mean()), 2), round(float(zz), 1)
        r = dict(media_hz=float(x.mean()), ventanas={'-2..-1': v(-2, -1), '-1..-0.5': v(-1, -0.5), '-0.5..-0.2': v(-0.5, -0.2),
                                                    '-0.2..0': v(-0.2, 0), '0..0.3': v(0, 0.3)})
        out['causa'][k] = r
        print(f"  {k:24s} media {x.mean():6.2f} Hz | " + ' | '.join(f"{n}: {a:6.2f} (z {b:+.1f})" for n, (a, b) in r['ventanas'].items()))
    # correlación entre la tasa de cada estación (suavizada 0,5 s) y la mano derecha
    print('\n   correlación con la mano derecha (suavizado 0,5 s) y con la izquierda')
    nuc = np.ones(int(0.5 * s)) / int(0.5 * s)
    md, mi = Xn[:, col['mano_D']], Xn[:, col['mano_I']]
    out['correlacion'] = {}
    for k in est:
        x = np.convolve(Xn[:, col[f'hz_{k}']], nuc, 'same')
        cd, ci = float(np.corrcoef(x, md)[0, 1]), float(np.corrcoef(x, mi)[0, 1])
        out['correlacion'][k] = [cd, ci]
        print(f'  {k:24s} D {cd:+.3f}   I {ci:+.3f}')

    # ---------------- D. el movimiento
    print('\nD. Movimiento por bloques de 5 min (media de la subida de cada mano; fracción > 0,05)')
    out['movimiento'] = {}
    for nombre, X in (('contingente', Xc), ('nada', Xn)):
        b = int(300 * s)
        filas = []
        for i in range(0, X.shape[0] - b + 1, b):
            d_, i_ = X[i:i + b, col['mano_D']], X[i:i + b, col['mano_I']]
            filas.append([round(float(d_.mean()), 4), round(float(i_.mean()), 4), round(float((d_ > 0.05).mean()), 3),
                          round(float((i_ > 0.05).mean()), 3), int(X[i:i + b, col['gota']].sum())])
        out['movimiento'][nombre] = filas
        print(' ', nombre, filas)
    for k in ('moto_hombro_flexor_D', 'moto_hombro_flexor_I', 'm1_et_I', 'put_d1_I', 'put_d2_I', 'gpi_I', 'vl_I'):
        b = int(300 * s)
        print(f'  {k:24s} Hz por bloque, con premio:', [round(float(Xc[i:i + b, col[f"hz_{k}"]].mean()), 2) for i in range(0, Xc.shape[0] - b + 1, b)],
              ' sin:', [round(float(Xn[i:i + b, col[f"hz_{k}"]].mean()), 2) for i in range(0, Xn.shape[0] - b + 1, b)])
    guardar('m1_analisis', out)


if __name__ == '__main__':
    main()
