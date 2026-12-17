# -*- coding: utf-8 -*-
"""S1. Censo de la vía por la que el premio puede cambiar el movimiento, sin simular.

Cuenta neuronas y sinapsis en cada estación del lazo motor (M1 -> putamen -> pálido -> tálamo -> M1 ->
motoneuronas) y mide si hay canales separados: cuántas neuronas distintas de la estación anterior alcanza
cada neurona, y cuánto se solapan las entradas de dos neuronas de la misma estación."""
import numpy as np

from comun import cerebro, sinapsis, guardar, nk, REGLAS


def main():
    c = cerebro(hilos=1)
    r = c.red
    out = {}
    # ---- sinapsis por regla
    por = {}
    for q in range(r.n_proy):
        k = REGLAS[int(r.pr_regla[q])]
        por[k] = por.get(k, 0) + int(r.pr_nsin[q])
    tot = sum(por.values())
    out['sinapsis_por_regla'] = {k: [v, round(100.0 * v / tot, 2)] for k, v in sorted(por.items())}
    print('sinapsis por regla:', out['sinapsis_por_regla'])
    # ---- neuronas por estación
    est = ['ctx.m1.I.L23_IT', 'ctx.m1.I.L5_IT', 'ctx.m1.I.L5_ET', 'ctx.sma.I.L5_ET', 'ctx.premotor.I.L5_ET',
           'gb.putamen.I.dMSN', 'gb.putamen.I.iMSN', 'gb.caudate.I.dMSN', 'gb.accumbens.I.dMSN', 'gb.gpe.I.GABA',
           'gb.stn.I.glu', 'gb.gpi.I.GABA', 'gb.snr.I.GABA', 'tal.vl.I.TC', 'tal.va.I.TC', 'gb.snc.I.DA', 'gb.vta.I.DA',
           'sal.medular.D.motoneuronas', 'cbl.hemisferio.I.purkinje', 'bul.oliva.I.glu', 'hip.ca3.I.pir',
           'amg.bla.I.pir']
    out['neuronas'] = {}
    for n in est:
        if n in r.idx:
            out['neuronas'][n] = int(r.pop_n[r.idx[n]])
    print('neuronas:', out['neuronas'])
    print('total', r.N, 'dinámicas', r.n_din)

    def entradas(origen, destino):
        """dict destino -> conjunto de orígenes, y regla, de las proyecciones origen -> destino."""
        d, reglas, n = {}, set(), 0
        for q in range(r.n_proy):
            if r.nombres[int(r.pr_src[q])] == origen and r.nombres[int(r.pr_dst[q])] == destino:
                clave, w, _ = sinapsis(c, q)
                s, j = clave // r.N, clave % r.N
                for a, b in zip(s.tolist(), j.tolist()):
                    d.setdefault(b, set()).add(a)
                reglas.add(REGLAS[int(r.pr_regla[q])])
                n += clave.size
        return d, reglas, n

    def canal(origen, destino):
        d, reglas, n = entradas(origen, destino)
        nS, nT = int(r.pop_n[r.idx[origen]]), int(r.pop_n[r.idx[destino]])
        if not d:
            return None
        conv = np.mean([len(v) for v in d.values()])
        js = list(d.values())
        sol = []
        for i in range(len(js)):
            for k in range(i + 1, len(js)):
                u = len(js[i] | js[k])
                sol.append(len(js[i] & js[k]) / u if u else 0.0)
        return dict(origen=nS, destino=nT, sinapsis=n, regla=sorted(reglas),
                    origenes_por_destino=round(float(conv), 1), fraccion_del_origen=round(float(conv) / nS, 2),
                    solapamiento_medio=round(float(np.mean(sol)), 2) if sol else None)

    lazo = [('ctx.m1.I.L5_IT', 'gb.putamen.I.dMSN'), ('ctx.m1.I.L5_ET', 'gb.putamen.I.dMSN'),
            ('ctx.sma.I.L5_IT', 'gb.putamen.I.dMSN'), ('ctx.premotor.I.L5_IT', 'gb.putamen.I.dMSN'),
            ('ctx.s1.I.L5_IT', 'gb.putamen.I.dMSN'),
            ('gb.putamen.I.dMSN', 'gb.gpi.I.GABA'), ('gb.putamen.I.iMSN', 'gb.gpe.I.GABA'),
            ('gb.gpe.I.GABA', 'gb.gpi.I.GABA'), ('gb.stn.I.glu', 'gb.gpi.I.GABA'),
            ('gb.gpi.I.GABA', 'tal.vl.I.TC'), ('gb.gpi.I.GABA', 'tal.va.I.TC'),
            ('tal.vl.I.TC', 'ctx.m1.I.L5_IT'), ('tal.vl.I.TC', 'ctx.m1.I.L23_IT'), ('tal.vl.I.TC', 'ctx.m1.I.L5_ET'),
            ('ctx.m1.I.L23_IT', 'ctx.m1.I.L5_ET'), ('ctx.m1.I.L5_IT', 'ctx.m1.I.L5_ET'),
            ('ctx.m1.I.L5_ET', 'sal.medular.D.motoneuronas')]
    out['lazo'] = {}
    for a, b in lazo:
        if a in r.idx and b in r.idx:
            x = canal(a, b)
            out['lazo'][f'{a} -> {b}'] = x
            print(f'{a} -> {b}:', x)
    # ---- qué llega a cada motoneurona del brazo derecho
    mot = 'sal.medular.D.motoneuronas'
    out['motoneuronas'] = {}
    for g in ('hombro_flexor', 'hombro_extensor', 'codo_flexor', 'codo_extensor'):
        a, b = r.rango(mot, g)
        filas = {}
        for q in range(r.n_proy):
            if r.nombres[int(r.pr_dst[q])] != mot:
                continue
            clave, w, _ = sinapsis(c, q)
            j = clave % r.N
            m = (j >= a) & (j < b)
            if m.any():
                o = r.nombres[int(r.pr_src[q])]
                f = filas.setdefault(o, [0, REGLAS[int(r.pr_regla[q])], 0.0])
                f[0] += int(m.sum())
                f[2] += float((w[m] * r.pr_wmax[q] * r.pr_gan[q]).sum())
        out['motoneuronas'][g] = {'neuronas': b - a, 'entradas': filas}
        print(g, b - a, 'neuronas;', {k: (v[0], v[1], round(v[2], 3)) for k, v in sorted(filas.items(), key=lambda kv: -kv[1][2])})
    # ---- sinapsis de tres factores por territorio
    da = {}
    for q in c.q.q_da:
        d = r.nombres[int(r.pr_dst[q])]
        k = d.split('.')[1] + ' ' + d.split('.')[3]
        da[k] = da.get(k, 0) + int(r.pr_nsin[q])
    out['da_por_territorio'] = da
    print('sinapsis de tres factores:', da)
    # ---- homeostasis: factor y modo por población relevante
    out['homeostasis'] = {}
    for n in est:
        if n in r.idx:
            i = r.idx[n]
            out['homeostasis'][n] = dict(objetivo_hz=float(r.pp_obj[i]), modo='intrinseca' if r.pp_hmodo[i] else 'escala',
                                         factor=float(r.pp_hf[i]))
    print('homeostasis:', out['homeostasis'])
    print('cfg', c.cfg, 'plast', c.q.plast)
    guardar('s1_censo', out)


if __name__ == '__main__':
    main()
