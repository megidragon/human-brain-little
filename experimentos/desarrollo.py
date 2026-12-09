# -*- coding: utf-8 -*-
"""
Experimento 1 · Desarrollo: la red nace sin una sola sinapsis y se cablea sola.

    python experimentos/desarrollo.py [escala] [segundos]

Guarda el cerebro adulto en resultados/estado_adulto_<escala>/ (lo reutilizan
los demás experimentos) y escribe resultados/desarrollo_<escala>.md con las
figuras correspondientes.
"""
import sys
import time

import numpy as np

from comun import RESULTADOS, argumentos, carpeta_estado, escribir, guardar_json
from cerebro import Cerebro, Raster, Registro, SISTEMAS

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402

def objetivo(c, patron):
    """Tasa objetivo de la homeostasis (media ponderada por neuronas) de un sistema."""
    r = c.red
    ids = np.array([i for i in c.ids(patron) if r.pop_modo[i] != 1], np.int64)     # 1 = fuente
    if not len(ids):
        return '—'
    return f'{float((r.pp_obj[ids] * r.pop_n[ids]).sum() / r.pop_n[ids].sum()):.2f}'


RASTER = {
    'retina': 'ent.retina.I.nasal', 'LGN': 'tal.lgn.I.TC', 'V1 L4': 'ctx.v1.I.L4', 'V1 L2/3': 'ctx.v1.I.L23_IT',
    'V1 PV': 'ctx.v1.I.PV', 'dlPFC L2/3': 'ctx.dlpfc.I.L23_IT', 'M1 L5 ET': 'ctx.m1.I.L5_ET',
    'CA3': 'hip.ca3.I.pir', 'amígdala BLA': 'amg.bla.I.pir', 'putamen dMSN': 'gb.putamen.I.dMSN',
    'putamen iMSN': 'gb.putamen.I.iMSN', 'GPe': 'gb.gpe.I.GABA', 'STN': 'gb.stn.I.glu', 'GPi': 'gb.gpi.I.GABA',
    'SNc DA': 'gb.snc.I.DA', 'rafe 5-HT': 'mes.rafe_dorsal.M.5HT', 'LC NA': 'pon.lc.I.NA',
    'Purkinje': 'cbl.crusI.I.purkinje', 'dentado': 'cbl.dentado.I.glu', 'oliva': 'bul.oliva.I.IO',
    'pre-Bötzinger': 'bul.prebotzinger.I.ritmo', 'motoneuronas': 'sal.medular.I.motoneuronas',
}


def main():
    escala = argumentos(0.02)
    segundos = float(sys.argv[2]) if len(sys.argv) > 2 else 30.0
    t_ini = time.time()
    c = Cerebro(escala=escala)
    r = c.red
    c.historia.append(c.instantanea())
    c.desarrollar(segundos, informe=1.5 if segundos <= 40 else 3.0)
    hist_dev = list(c.historia)
    t_dev = c.t_pared
    c.madurar()
    c.guardar(carpeta_estado(escala))
    t_total = c.t_pared

    # ------------------------------------------------ actividad espontánea del adulto
    grupos = {'corteza (piramidales)': 'ctx.*.L23_IT ctx.*.L5_IT', 'tálamo': 'tal.*.TC',
              'hemisferio izquierdo': 'ctx.*.I.L23_IT', 'hemisferio derecho': 'ctx.*.D.L23_IT',
              'estriado': 'gb.*.dMSN gb.*.iMSN', 'Purkinje': 'cbl.*.purkinje'}
    reg = Registro(c, grupos)
    ras = Raster(c, RASTER, por_grupo=30)
    m = c.medir(10000)
    reg.cerrar()
    ras.cerrar()
    tasas = m.sistemas()
    pesos = c.pesos()
    sin = c.sinapsis()

    # espectro de la tasa poblacional cortical
    x = reg.tasas['corteza (piramidales)']
    f = np.fft.rfftfreq(len(x), 0.01)
    pot = np.abs(np.fft.rfft(x - x.mean())) ** 2
    bandas = [('lenta (<1 Hz)', 0.1, 1), ('delta (1-4)', 1, 4), ('theta (4-8)', 4, 8), ('alfa (8-13)', 8, 13),
              ('beta (13-30)', 13, 30), ('gamma baja (30-50)', 30, 50.1)]
    tot = pot[1:].sum()
    espectro = {n: float(pot[(f >= a) & (f < b)].sum() / tot) for n, a, b in bandas}
    pico = float(f[1:][np.argmax(pot[1:])])
    cv = float(x.std() / x.mean())
    xi, xd = reg.tasas['hemisferio izquierdo'], reg.tasas['hemisferio derecho']
    k = len(xi) - len(xi) % 10
    corr_h = float(np.corrcoef(xi[:k].reshape(-1, 10).mean(1), xd[:k].reshape(-1, 10).mean(1))[0, 1])

    # ------------------------------------------------ figuras
    suf = f'{escala:g}'
    t = np.array([h['t'] for h in hist_dev])
    fig, ax = plt.subplots(1, 3, figsize=(16, 4.6))
    ax[0].plot(t, [h['sinapsis']['total'] / 1e6 for h in hist_dev], 'k-', lw=2, label='existentes')
    ax[0].plot(t, [h['objetivo'] / 1e6 for h in hist_dev], 'r--', label='objetivo del genoma')
    for d, col in (('corteza', 'C0'), ('cerebelo', 'C2'), ('resto', 'C1')):
        ax[0].plot(t, [h['sinapsis'].get(d, 0) / 1e6 for h in hist_dev], color=col, lw=1, label=d)
    ax[0].set_xlabel('tiempo simulado (s)'); ax[0].set_ylabel('sinapsis (millones)')
    ax[0].set_title('Sinaptogénesis, sobreproducción y poda'); ax[0].legend(fontsize=8)
    for nom in ('corteza · piramidales', 'corteza · interneuronas', 'tálamo · relevo', 'estriado · vía directa (D1)',
                'dopamina (SNc/ATV)', 'cerebelo · granulosas', 'salida · motoneuronas'):
        ax[1].plot(t, [h['tasas'][nom] for h in hist_dev], label=nom)
    ax[1].set_xlabel('tiempo simulado (s)'); ax[1].set_ylabel('tasa media (Hz)'); ax[1].set_yscale('log')
    ax[1].set_title('Actividad durante el desarrollo'); ax[1].legend(fontsize=7)
    for nom in ('DA', '5HT', 'NA', 'ACh', 'HIS', 'ORX'):
        ax[2].plot(t, [h['niveles'][nom] for h in hist_dev], label=nom)
    ax[2].axhline(1.0, color='gray', lw=0.5)
    ax[2].set_xlabel('tiempo simulado (s)'); ax[2].set_ylabel('nivel relativo al tónico')
    ax[2].set_title('Neuromoduladores durante el desarrollo'); ax[2].legend(fontsize=8)
    fig.tight_layout(); fig.savefig(f'{RESULTADOS}/desarrollo_{suf}.png', dpi=110); plt.close(fig)

    fig, ax = plt.subplots(2, 1, figsize=(15, 9), gridspec_kw={'height_ratios': [3, 1]}, sharex=True)
    sel = ras.t >= ras.t.min() + 0.0
    t0 = c.t / 1000.0 - 10.0
    v = (ras.t >= t0 + 6.0) & (ras.t < t0 + 9.0)
    ax[0].plot(ras.t[v] - t0, ras.fila[v], 'k.', ms=1.5)
    for nom, a, b in ras.etiquetas:
        ax[0].axhline(a - 0.5, color='C0', lw=0.3)
    ax[0].set_yticks([(a + b) / 2 for _, a, b in ras.etiquetas])
    ax[0].set_yticklabels([n for n, _, _ in ras.etiquetas], fontsize=8)
    ax[0].set_ylim(-1, ras.n); ax[0].invert_yaxis()
    ax[0].set_title('Actividad espontánea del cerebro adulto (30 neuronas por población, 3 s)')
    tt = reg.t - t0
    w = (tt >= 6.0) & (tt < 9.0)
    ax[1].plot(tt[w], reg.tasas['hemisferio izquierdo'][w], label='corteza izquierda (L2/3)')
    ax[1].plot(tt[w], reg.tasas['hemisferio derecho'][w], label='corteza derecha (L2/3)')
    ax[1].plot(tt[w], reg.tasas['tálamo'][w], label='tálamo', lw=0.8)
    ax[1].set_xlabel('tiempo (s)'); ax[1].set_ylabel('tasa poblacional (Hz)'); ax[1].legend(fontsize=8)
    fig.tight_layout(); fig.savefig(f'{RESULTADOS}/raster_{suf}.png', dpi=110); plt.close(fig)

    fig, ax = plt.subplots(figsize=(7, 4))
    ax.semilogy(f[1:], pot[1:] / tot)
    ax.set_xlabel('frecuencia (Hz)'); ax.set_ylabel('potencia relativa'); ax.set_xlim(0, 50)
    ax.set_title('Espectro de la tasa poblacional de la corteza')
    fig.tight_layout(); fig.savefig(f'{RESULTADOS}/espectro_{suf}.png', dpi=110); plt.close(fig)

    # ------------------------------------------------ informe
    def miles(n):
        return f'{int(n):,}'.replace(',', '.')
    L = [f'# Desarrollo de la red · escala {escala:g}', '',
         f'- Neuronas: **{miles(r.N)}** ({miles(r.n_fuente)} receptoras, {miles(r.n_din - r.n_fuente)} dinámicas, '
         f'{miles(r.n_gr)} granulosas del cerebelo por eventos).',
         f'- Poblaciones: {r.n_pop} · proyecciones permitidas por el genoma: {r.n_proy}.',
         f'- Sinapsis al nacer: **0**. Sinapsis del adulto: **{miles(sin["total"])}** '
         f'(corteza {miles(sin.get("corteza", 0))}, cerebelo {miles(sin.get("cerebelo", 0))}, resto {miles(sin.get("resto", 0))}).',
         f'- Máximo durante la sobreproducción: {miles(max(h["sinapsis"]["total"] for h in hist_dev))}.',
         f'- Tiempo simulado: {segundos:g} s de desarrollo + 12 s de maduración + 10 s de registro.',
         f'- Tiempo real: {t_dev:.0f} s el desarrollo, {t_total:.0f} s hasta el adulto, {c.t_pared:.0f} s en total '
         f'({r.hilos} hilos, {r.memoria_mb():.0f} MB). Pasos con el anillo de espigas saturado: {c.desbordes}.', '',
         f'![desarrollo](desarrollo_{suf}.png)', '',
         '## Cronología', '', '| t (s) | Sinapsis (M) | % del objetivo | Piramidales (Hz) | Tálamo (Hz) | Dopamina (Hz) | Purkinje (Hz) | Escalado mediano |',
         '|---:|---:|---:|---:|---:|---:|---:|---:|']
    for h in hist_dev:
        L.append(f"| {h['t']:.1f} | {h['sinapsis']['total'] / 1e6:.3f} | {100.0 * h['sinapsis']['total'] / max(1, h['objetivo']):.1f} | "
                 f"{h['tasas']['corteza · piramidales']:.2f} | {h['tasas']['tálamo · relevo']:.2f} | "
                 f"{h['tasas']['dopamina (SNc/ATV)']:.2f} | {h['tasas']['cerebelo · Purkinje']:.1f} | {h['esc_mediana']:.2f} |")
    L += ['', '## Actividad espontánea del adulto (10 s, sin estímulos)', '',
          '| Sistema | Tasa media (Hz) | Objetivo de la homeostasis (Hz) |', '|---|---:|---:|']
    for nom, pat in SISTEMAS:
        L.append(f'| {nom} | {tasas[nom]:.2f} | {objetivo(c, pat)} |')
    L += ['', f'![raster](raster_{suf}.png)', '',
          '### Ritmos', '',
          f'- Coeficiente de variación de la tasa poblacional cortical (ventanas de 10 ms): **{cv:.2f}**.',
          f'- Pico del espectro: **{pico:.1f} Hz**.',
          f'- Correlación entre la actividad de los dos hemisferios (ventanas de 100 ms): **{corr_h:.2f}**.', '',
          '| Banda | Fracción de la potencia |', '|---|---:|']
    L += [f'| {n} | {v:.2f} |' for n, v in espectro.items()]
    L += ['', f'![espectro](espectro_{suf}.png)', '', '## Pesos sinápticos del adulto', '',
          '| Regla de plasticidad | Sinapsis | Peso medio (w / w_max) |', '|---|---:|---:|']
    for nom, d in pesos.items():
        L.append(f"| {nom} | {miles(d['sinapsis'])} | {d['w_rel']:.2f} |")
    niv = m.niveles                     # media de los 10 s de registro
    L += ['', '## Neuromoduladores en reposo (media de 10 s; 1 = nivel tónico)', '',
          '| ' + ' | '.join(niv) + ' |', '|' + '---:|' * len(niv),
          '| ' + ' | '.join(f'{v:.2f}' for v in niv.values()) + ' |', '']
    ruta = escribir(f'desarrollo_{suf}.md', '\n'.join(L))
    guardar_json(f'desarrollo_{suf}.json', dict(historia=hist_dev, tasas=tasas, pesos=pesos, sinapsis=sin,
                                               espectro=espectro, pico=pico, cv=cv, corr_hemisferios=corr_h,
                                               niveles=niv, t_real=c.t_pared, t_real_desarrollo=t_dev))
    print('Informe:', ruta, '| tiempo real total', round(time.time() - t_ini, 1), 's')


if __name__ == '__main__':
    main()
