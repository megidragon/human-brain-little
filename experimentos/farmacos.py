# -*- coding: utf-8 -*-
"""
Experimento 3 · Reacción a los químicos.

    python experimentos/farmacos.py [escala] [todos|rapido|dosis|beta]

A) Matriz fármaco × sistema.  El mismo cerebro adulto, desde el mismo instante
   y con la misma secuencia de azar, se simula sin fármaco y con cada fármaco
   de `genoma/quimica.py`: la diferencia se debe solo al fármaco.  Para saber
   cuánto cambia la red por sí sola se añaden simulaciones «placebo»: el mismo
   cerebro, sin fármaco, con otra realización del ruido de fondo (otra semilla
   del azar).  Un cambio solo cuenta si supera con claridad ese ruido.
B) Pruebas funcionales:
   1. lesión de la sustancia negra compacta (parkinsonismo) y levodopa;
   2. analgesia: respuesta al dolor con morfina, y con morfina + naloxona;
   3. recompensa: respuesta dopaminérgica al dulce con cocaína, haloperidol y reserpina.

Los modos «dosis» y «beta» son experimentos aparte y más cortos:
  dosis  curvas dosis-respuesta de cuatro fármacos (informe `dosis_<escala>.md`);
  beta   ritmo del bucle subtalámico–pálido externo, con resolución de 1 ms, en la
         red sana y con la lesión de la sustancia negra (informe `beta_<escala>.md`).
"""
import json
import os
import sys
import time
from collections import OrderedDict

import numpy as np

from comun import RESULTADOS, Banco, argumentos, ensayos, escribir, guardar_json
from cerebro import Raster, Registro

COLUMNAS = OrderedDict([
    ('Pir.', 'ctx.*.L23_IT ctx.*.L5_IT ctx.*.L5_ET ctx.*.L6_CT ctx.*.L4'),
    ('L5 ET', 'ctx.*.L5_ET'),
    ('PV', 'ctx.*.PV'),
    ('VIP', 'ctx.*.VIP'),
    ('Tálamo', 'tal.*.TC'),
    ('TRN', 'tal.trn.*'),
    ('dMSN', 'gb.*.dMSN'),
    ('iMSN', 'gb.*.iMSN'),
    ('GPe', 'gb.gpe.*'),
    ('GPi/SNr', 'gb.gpi.* gb.snr.*'),
    ('Hipoc.', 'hip.ca3.*.pir hip.ca1.*.pir hip.sub.*.pir'),
    ('Amíg.', 'amg.bla.*.pir'),
    ('N. DA', 'gb.snc.*.DA gb.vta.*.DA'),
    ('N. 5-HT', 'mes.rafe_*.M.5HT'),
    ('N. NA', 'pon.lc.*.NA'),
    ('N. ACh', 'prb.ch4.*.ACh prb.septum.*.ACh mes.ppn.*.ACh'),
    ('N. HIS', 'hpt.tmn.*.HIS'),
    ('N. ORX', 'hpt.lh.*.ORX'),
    ('Purk.', 'cbl.*.purkinje'),
    ('Moton.', 'sal.medular.*'),
    ('Simp.', 'sal.auto.*.simpatico'),
])
NIVELES = OrderedDict([
    ('DA estriado', ('DA', 'putamen')), ('DA accumbens', ('DA', 'accumbens')), ('DA prefrontal', ('DA', 'dlpfc')),
    ('5-HT corteza', ('5HT', 'dlpfc')), ('NA corteza', ('NA', 'dlpfc')), ('ACh corteza', ('ACh', 'dlpfc')),
    ('HIS', ('HIS', None)), ('ORX', ('ORX', None)), ('OPI', ('OPI', 'midbrain')),
])
RAPIDO = ['cocaina', 'anfetamina', 'isrs', 'reserpina', 'haloperidol', 'cafeina', 'nicotina', 'morfina',
          'benzodiacepina', 'ketamina', 'clonidina', 'psilocibina']
T_ESTAB, T_MEDIDA = 1500, 2500
N_PLACEBO = 6
NOTA_BETA = ('Ese ritmo existe también en la red sana: el subtalámico y el pálido externo oscilan juntos a unos 27 Hz. '
             'Esta fracción sale, además, de la serie de 10 ms del registro general, que solo llega a 50 Hz. La medida '
             'fina, espiga a espiga y con repeticiones, está en `beta_<escala>.md` (modo «beta»): con la lesión la '
             'potencia entre 13 y 30 Hz no aumenta, así que la red no reproduce la «beta» exagerada del parkinsonismo.')
# curvas dosis-respuesta (modo «dosis»)
CURVAS = ['benzodiacepina', 'cafeina', 'cocaina', 'haloperidol']
DOSIS = [0.25, 0.5, 1.0, 2.0]
LECT_CURVA = ['Pir.', 'Tálamo', 'dMSN', 'iMSN', 'N. NA', 'DA estriado', 'NA corteza']
# ritmo del bucle subtalámico–pálido externo (modo «beta»)
POB_BETA = OrderedDict([
    ('núcleo subtalámico', 'gb.stn.*'),
    ('globo pálido externo', 'gb.gpe.*'),
    ('corteza motora · capa 5', 'ctx.m1.*.L5_ET ctx.premotor.*.L5_ET ctx.sma.*.L5_ET'),
])
BANDAS = OrderedDict([('por debajo de 13 Hz', (1.0, 13.0)), ('entre 13 y 30 Hz (beta)', (13.0, 30.0)),
                      ('entre 30 y 100 Hz', (30.0, 100.0))])
ART_BETA = {'núcleo subtalámico': 'el núcleo subtalámico', 'globo pálido externo': 'el globo pálido externo',
            'corteza motora · capa 5': 'la capa 5 de la corteza motora'}
K_BETA = 'potencia entre 13 y 30 Hz (beta)'
K_PICO = 'frecuencia del pico (Hz)'
K_FRAC = 'fracción de la potencia entre 13 y 30 Hz'
N_REP_BETA = 4


def medir_condicion(c, preparar_condicion=None):
    """Aplica la condición, deja estabilizar y mide tasas, niveles y sincronía cortical."""
    if preparar_condicion:
        preparar_condicion(c)
    c.avanzar(T_ESTAB)
    reg = Registro(c, {'ctx': COLUMNAS['Pir.'], 'stn': 'gb.stn.*'})
    m = c.medir(T_MEDIDA)
    reg.cerrar()
    x = reg.tasas['ctx']
    out = {k: m.tasa(p) for k, p in COLUMNAS.items()}
    out.update({k: m.nivel(s, r) for k, (s, r) in NIVELES.items()})
    out['CV corteza'] = float(x.std() / max(1e-9, x.mean()))
    s = reg.tasas['stn']
    f = np.fft.rfftfreq(len(s), 0.01)
    pot = np.abs(np.fft.rfft(s - s.mean())) ** 2
    out['beta STN'] = float(pot[(f >= 13) & (f < 30)].sum() / max(1e-12, pot[1:].sum()))
    return out


def pct(v, b):
    return 100.0 * (v - b) / max(abs(b), 1e-6)


def celda(v, b, ruido):
    """Cambio en % respecto de la línea base; en negrita si supera 3 veces el ruido del placebo."""
    d = pct(v, b)
    txt = f'{d:+.0f}'
    return f'**{txt}**' if abs(d) > 3.0 * ruido and abs(d) >= 2.0 else txt


def dosis_respuesta(B, escala, t0):
    """Curvas dosis-respuesta: ¿el efecto crece poco a poco o la red cambia de estado de golpe?"""
    c = B.c
    Q = c.red.genoma.quimica
    base = medir_condicion(B.reponer())
    # el ruido del placebo es el de la matriz si esta ya se midió sobre este mismo cerebro (misma línea base)
    ruido = None
    ruta_m = os.path.join(RESULTADOS, f'farmacos_{escala:g}.json')
    if os.path.exists(ruta_m):
        with open(ruta_m, encoding='utf-8') as fh:
            m = json.load(fh).get('matriz', {})
        if all(abs(m.get('base', {}).get(k, -1.0) - base[k]) < 1e-9 for k in LECT_CURVA):
            ruido = {k: m['ruido_placebo'][k] for k in LECT_CURVA}
    if ruido is None:
        placebos = [medir_condicion(B.reponer(placebo=k + 1)) for k in range(N_PLACEBO)]
        ruido = {k: float(np.sqrt(np.mean([pct(p[k], base[k]) ** 2 for p in placebos]))) for k in LECT_CURVA}
    print(f'línea base y ruido del placebo listos | {time.time() - t0:.0f} s', flush=True)
    res = OrderedDict()
    for f in CURVAS:
        res[f] = OrderedDict()
        for d in DOSIS:
            res[f][f'{d:g}'] = r = medir_condicion(B.reponer(), lambda c, f=f, d=d: c.farmaco(f, d))
            print(f'{f} × {d:g}: pir {pct(r["Pir."], base["Pir."]):+.0f} %, tálamo '
                  f'{pct(r["Tálamo"], base["Tálamo"]):+.0f} % | {time.time() - t0:.0f} s', flush=True)
    L = [f'# Curvas dosis-respuesta · escala {escala:g}', '',
         f'Red de {c.red.N:,} neuronas.'.replace(',', '.') + ' Cableado, aprendizaje y homeostasis congelados. Cada '
         f'celda es una simulación que parte del mismo cerebro adulto: se aplica el fármaco a la dosis indicada, se '
         f'esperan {T_ESTAB / 1000:g} s y se miden {T_MEDIDA / 1000:g} s. Cambio en % respecto de la simulación sin '
         f'fármaco; en **negrita**, los que superan 3 veces el ruido del placebo ({N_PLACEBO} simulaciones sin fármaco '
         'con otra realización del ruido de fondo). La dosis 1 es la de la matriz de `farmacos_<escala>.md`; la escala de '
         'dosis es propia del modelo (multiplica linealmente el efecto del fármaco sobre su diana).', '',
         '| Fármaco | Dosis | ' + ' | '.join(LECT_CURVA) + ' |', '|---|---:|' + '---:|' * len(LECT_CURVA),
         '| *línea base (Hz o nivel)* | | ' + ' | '.join(f'{base[k]:.2f}' for k in LECT_CURVA) + ' |',
         '| *ruido (placebo, %)* | | ' + ' | '.join(f'{ruido[k]:.1f}' for k in LECT_CURVA) + ' |']
    for f in CURVAS:
        for d, r in res[f].items():
            L.append(f'| {f} | {d} | ' + ' | '.join(celda(r[k], base[k], ruido[k]) for k in LECT_CURVA) + ' |')
    L += ['', 'Pir.: piramidales de la corteza; dMSN e iMSN: neuronas espinosas de las vías directa e indirecta del '
              'estriado; N. NA: neuronas del locus coeruleus; «DA estriado» y «NA corteza»: concentración de dopamina '
              'en el putamen y de noradrenalina en la corteza prefrontal.', '',
          '| Fármaco | Mecanismo |', '|---|---|']
    L += [f"| {f} | {Q.FARMACOS[f]['doc']} |" for f in CURVAS]
    L.append('')
    suf = f'{escala:g}'
    ruta = escribir(f'dosis_{suf}.md', chr(10).join(L))
    guardar_json(f'dosis_{suf}.json', dict(base=base, ruido_placebo=ruido, curvas=res))
    print(f'Informe: {ruta} | {time.time() - t0:.0f} s reales')


def espectro_poblaciones(c, ms):
    """Avanza `ms` registrando cada espiga de las poblaciones de POB_BETA.  Devuelve, por población, la tasa media,
    la frecuencia del pico y la potencia (Hz²) de la tasa poblacional en cada banda.

    La tasa se construye con resolución de 1 ms, así que el espectro llega a 500 Hz; con la serie de 10 ms de
    `Registro` los armónicos de un ritmo de 27 Hz (54, 81 Hz…) se pliegan sobre las bandas bajas.  A cada banda se
    le resta el ruido de disparo: el nivel del espectro entre 200 y 400 Hz, donde ya no hay ritmo y solo queda el
    efecto de sumar un número finito de neuronas (mediana / ln 2, para que los armónicos no lo inflen)."""
    ras = Raster(c, POB_BETA, por_grupo=10 ** 9)
    ini = c.t
    c.avanzar(ms)
    ras.cerrar()
    paso = np.rint(ras.t * 1000.0).astype(np.int64) - ini
    f = np.fft.rfftfreq(ms, 1e-3)
    out = OrderedDict()
    for nombre, a, b in ras.etiquetas:
        sel = (ras.fila >= a) & (ras.fila < b)
        tasa = np.bincount(paso[sel], minlength=ms)[:ms] / ((b - a) * 1e-3)        # Hz, milisegundo a milisegundo
        pot = 2.0 * np.abs(np.fft.rfft(tasa - tasa.mean())) ** 2 / ms ** 2          # su suma es la varianza de la tasa
        suelo = float(np.median(pot[(f >= 200.0) & (f < 400.0)]) / np.log(2.0))

        def banda(lo, hi):
            k = (f >= lo) & (f < hi)
            return float(max(0.0, pot[k].sum() - suelo * k.sum()))

        liso = np.convolve(pot, np.ones(5) / 5.0, 'same')                           # media móvil de 1 Hz
        k = (f >= 5.0) & (f < 100.0)
        d = OrderedDict()
        d['neuronas'] = int(b - a)
        d['tasa media (Hz)'] = float(tasa.mean())
        d[K_PICO] = float(f[k][np.argmax(liso[k])])
        for nb, (lo, hi) in BANDAS.items():
            d[f'potencia {nb}'] = banda(lo, hi)
        d[K_FRAC] = banda(13.0, 30.0) / max(banda(1.0, 100.0), 1e-12)
        out[nombre] = d
    return out


def ritmo_beta(B, escala, t0):
    """¿Aparece la «beta» exagerada del parkinsonismo?  Ritmo del núcleo subtalámico, del pálido externo y de la
    corteza motora en la red sana y con la lesión de la sustancia negra compacta."""
    ms = 2 * T_MEDIDA
    stn = list(POB_BETA)[0]
    sano, lesion, n_les = [], [], []
    for k in range(N_REP_BETA):
        c = B.reponer(placebo=k)
        c.avanzar(T_ESTAB)
        sano.append(espectro_poblaciones(c, ms))
        c = B.reponer(placebo=k)
        n_les.append(int(c.lesionar('gb.snc.*.DA', 0.9)))
        c.avanzar(T_ESTAB)
        lesion.append(espectro_poblaciones(c, ms))
        print(f'repetición {k + 1}: subtalámico, pico {sano[-1][stn][K_PICO]:.1f} → {lesion[-1][stn][K_PICO]:.1f} Hz; '
              f'beta {sano[-1][stn][K_BETA]:.1f} → {lesion[-1][stn][K_BETA]:.1f} Hz² | {time.time() - t0:.0f} s',
              flush=True)
    n_red = int(B.c.red.N)
    ruta = informe_beta(escala, n_red, sano, lesion, n_les)
    guardar_json(f'beta_{escala:g}.json', dict(neuronas_red=n_red, sano=sano, lesion=lesion,
                                               neuronas_destruidas=n_les))
    print(f'Informe: {ruta} | {time.time() - t0:.0f} s reales')


def informe_beta(escala, n_red, sano, lesion, n_les):
    """Escribe `beta_<escala>.md` con las medidas de `ritmo_beta` (o con las de su JSON)."""
    ms = 2 * T_MEDIDA
    n_rep = len(sano)
    stn, gpe, _ = list(POB_BETA)

    def valores(pob, clave):
        return [x[pob][clave] for x in sano], [x[pob][clave] for x in lesion]

    def media(pob, clave, serie):
        return float(np.mean([x[pob][clave] for x in serie]))

    def claro(pob, clave):
        """Todos los valores de una condición quedan a un mismo lado de todos los de la otra."""
        s, l = valores(pob, clave)
        return min(l) > max(s) or max(l) < min(s)

    def cifra(clave, v):
        if clave == K_PICO:
            return f'{v:.1f}'
        return f'{v:.1f}' if clave.startswith('potencia') and abs(v) >= 10.0 else f'{v:.2f}'

    def celda_rep(clave, v):
        return f'{cifra(clave, float(np.mean(v)))} ({cifra(clave, min(v))} a {cifra(clave, max(v))})'

    def cambio(clave, a, b):
        """Cambio de la media: en Hz para la frecuencia, en Hz² si la potencia de partida es casi nula, en % si no."""
        if clave == K_PICO:
            return f'{b - a:+.1f} Hz'
        if clave.startswith('potencia') and a < 1.0:
            return f'{b - a:+.1f} Hz²'
        return f'{pct(b, a):+.0f} %'

    azar = {2: 'una de cada 3 veces', 3: 'una de cada 10 veces', 4: 'unas 3 veces de cada 100',
            5: 'menos de una vez de cada 100'}.get(n_rep, 'pocas veces')
    L = [f'# Ritmo beta del subtalámico y del pálido externo · escala {escala:g}', '',
         f'Red de {n_red:,} neuronas.'.replace(',', '.') + ' Cableado, aprendizaje y homeostasis congelados. La '
         'pregunta: al quitar la dopamina, ¿aparece la oscilación beta (13–30 Hz) exagerada que caracteriza al '
         'parkinsonismo?', '',
         f'Se compara la red sana con la misma red tras destruir el 90 % de la sustancia negra compacta '
         f'({n_les[0]} neuronas de dopamina). Hay {n_rep} repeticiones de cada condición, cada una con otra '
         'realización del ruido de fondo; la primera es la de la prueba B1 de `farmacos_<escala>.md`, y cada lesión '
         f'destruye un 90 % elegido de nuevo al azar. En cada simulación se esperan {T_ESTAB / 1000:g} s y se '
         f'registran {ms / 1000:g} s de **todas** las espigas de cada población.', '',
         'Cómo se mide: con las espigas se construye la tasa de disparo de la población milisegundo a milisegundo y '
         'se calcula su espectro. La potencia de una banda es la parte de la varianza de esa tasa (Hz²) que cae en '
         'ella. A cada banda se le resta el ruido de disparo —el nivel del espectro entre 200 y 400 Hz, donde ya no '
         'hay ritmo—, que es lo que deja el sumar un número finito de neuronas y que, sin restarlo, infla las '
         'poblaciones pequeñas y las bandas anchas; un 0 significa que la banda no sobresale de ese ruido. En cada '
         'celda: media de las repeticiones y, entre paréntesis, el valor menor y el mayor. La columna «por '
         f'repetición» da el sentido del cambio en cada una de las {n_rep} parejas (mismo ruido de fondo, con y sin '
         'lesión). Un cambio va en **negrita** si todos los valores de una condición quedan a un mismo lado de todos '
         f'los de la otra; con {n_rep} repeticiones, eso ocurre por azar {azar}.', '']
    for pob in POB_BETA:
        L += [f'### {pob} ({sano[0][pob]["neuronas"]:,} neuronas)'.replace(',', '.'), '',
              '| Lectura | sano | lesión de la SNc | cambio | por repetición |', '|---|---:|---:|---:|:---:|']
        for clave in list(sano[0][pob])[1:]:
            s, l = valores(pob, clave)
            txt = cambio(clave, float(np.mean(s)), float(np.mean(l)))
            if claro(pob, clave):
                txt = f'**{txt}**'
            flechas = ' '.join('↑' if y > x else ('↓' if y < x else '=') for x, y in zip(s, l))
            unidad = ' (Hz²)' if clave.startswith('potencia') else ''
            L.append(f'| {clave}{unidad} | {celda_rep(clave, s)} | {celda_rep(clave, l)} | {txt} | {flechas} |')
        L.append('')

    def frase_beta(pob):
        a, b = media(pob, K_BETA, sano), media(pob, K_BETA, lesion)
        if claro(pob, K_BETA):
            return (f'{pob}: {"sube" if b > a else "baja"} de {cifra(K_BETA, a)} a {cifra(K_BETA, b)} Hz² '
                    f'({pct(b, a):+.0f} %)')
        return (f'{pob}: de {cifra(K_BETA, a)} a {cifra(K_BETA, b)} Hz² ({pct(b, a):+.0f} %), sin separarse de lo que '
                'varía de una repetición a otra')

    fs, fg = media(stn, K_PICO, sano), media(gpe, K_PICO, sano)
    juntos = (f'El subtalámico y el pálido externo oscilan a la misma frecuencia, {fs:.1f} Hz' if abs(fs - fg) < 0.05
              else f'El subtalámico oscila a {fs:.1f} Hz y el pálido externo a {fg:.1f} Hz')
    suben = [p for p in POB_BETA if claro(p, K_BETA) and media(p, K_BETA, lesion) > media(p, K_BETA, sano)]
    bajan = [p for p in POB_BETA if claro(p, K_BETA) and media(p, K_BETA, lesion) < media(p, K_BETA, sano)]
    otras = []
    for pob in (stn, gpe):
        for nb in BANDAS:
            clave = f'potencia {nb}'
            if clave != K_BETA and claro(pob, clave):
                a, b = media(pob, clave, sano), media(pob, clave, lesion)
                otras.append(f'{pob}, {nb}: de {cifra(clave, a)} a {cifra(clave, b)} Hz²')
    L += ['## Lectura', '',
          f'- **El ritmo ya está en la red sana.** {juntos}, y entre 13 y 30 Hz está el '
          f'{100.0 * media(stn, K_FRAC, sano):.0f} % de la potencia del subtalámico (de 1 a 100 Hz). Es un ritmo que '
          'la red tiene de por sí, no una consecuencia de la falta de dopamina.',
          f'- **Frecuencia tras la lesión.** El pico del subtalámico pasa de {fs:.1f} a '
          f'{media(stn, K_PICO, lesion):.1f} Hz'
          + (', en todas las repeticiones.' if claro(stn, K_PICO) else ', un cambio que no se separa de lo que varía '
             'de una repetición a otra.'),
          '- **Potencia entre 13 y 30 Hz tras la lesión.** ' + '; '.join(frase_beta(p) for p in POB_BETA) + '.',
          '- **Fuera de esa banda.** ' + ('Cambia con claridad: ' + '; '.join(otras) + '.' if otras else
                                          'En el subtalámico y el pálido externo nada cambia con claridad.')]
    if not suben:
        L.append('- **Conclusión.** En ninguna de las tres poblaciones aumenta con claridad la potencia entre 13 y '
                 '30 Hz: la red no reproduce la «beta» exagerada del parkinsonismo.'
                 + (' En ' + ' y en '.join(ART_BETA[p] for p in bajan) + ', de hecho, baja.' if bajan else ''))
    elif stn in suben or gpe in suben:
        L.append('- **Conclusión.** La potencia entre 13 y 30 Hz aumenta con claridad en: ' + ', '.join(suben)
                 + '. La red reproduce, al menos en parte, la «beta» exagerada del parkinsonismo.')
    else:
        L.append('- **Conclusión.** La potencia entre 13 y 30 Hz aumenta con claridad en: ' + ', '.join(suben)
                 + '. En el subtalámico y el pálido externo, donde se describe la «beta» exagerada del '
                 'parkinsonismo, no aumenta.')
    L += ['', 'La última fila de la prueba B1 de `farmacos_<escala>.md` es esta misma fracción, pero calculada con la '
              'serie de 10 ms del registro general, que solo llega a 50 Hz y no descuenta el ruido de disparo; por '
              'eso sus cifras no coinciden con las de aquí, que son la medida fina.', '']
    return escribir(f'beta_{escala:g}.md', chr(10).join(L))


def main():
    escala = argumentos(0.05)
    modo = sys.argv[2] if len(sys.argv) > 2 else 'todos'
    t0 = time.time()
    B = Banco(escala)
    c = B.c
    Q = c.red.genoma.quimica
    if modo == 'dosis':
        return dosis_respuesta(B, escala, t0)
    if modo == 'beta':
        return ritmo_beta(B, escala, t0)
    farmacos = list(Q.FARMACOS) if modo == 'todos' else RAPIDO
    datos = OrderedDict()

    # ------------------------------------------------------------------ A) matriz
    base = medir_condicion(B.reponer())
    placebos = [medir_condicion(B.reponer(placebo=k + 1)) for k in range(N_PLACEBO)]
    claves = list(COLUMNAS) + list(NIVELES) + ['CV corteza', 'beta STN']
    ruido = {k: float(np.sqrt(np.mean([pct(p[k], base[k]) ** 2 for p in placebos]))) for k in claves}
    print(f'línea base y placebos listos | {time.time() - t0:.0f} s', flush=True)
    res = OrderedDict()
    for f in farmacos:
        res[f] = medir_condicion(B.reponer(), lambda c, f=f: c.farmaco(f))
        print(f'{f}: pir {pct(res[f]["Pir."], base["Pir."]):+.0f} %, DA estriado ×{res[f]["DA estriado"]:.2f} | '
              f'{time.time() - t0:.0f} s', flush=True)
    datos['matriz'] = dict(base=base, ruido_placebo=ruido, farmacos=res)

    L = [f'# Reacción a los químicos · escala {escala:g}', '',
         f'Red de {c.red.N:,} neuronas.'.replace(',', '.') + ' Cableado, aprendizaje y homeostasis congelados: se mide el '
         'efecto agudo.', '',
         '## A) Matriz fármaco × sistema', '',
         f'Cada fila es una simulación que parte del **mismo cerebro adulto en el mismo instante**; se aplica el '
         f'fármaco (dosis 1), se esperan {T_ESTAB / 1000:g} s y se miden {T_MEDIDA / 1000:g} s. Las celdas son el cambio '
         'en % respecto de la simulación sin fármaco. En **negrita**, los cambios que superan 3 veces el ruido del '
         f'placebo (fila «ruido»: cambio cuadrático medio de {N_PLACEBO} simulaciones sin fármaco del mismo cerebro '
         'con otra realización del ruido de fondo; mide cuánto varía la red por sí sola de una ventana a otra).', '',
         '### Tasa de disparo de cada sistema (cambio en %)', '',
         '| Fármaco | ' + ' | '.join(COLUMNAS) + ' |', '|---|' + '---:|' * len(COLUMNAS),
         '| *línea base (Hz)* | ' + ' | '.join(f'{base[k]:.1f}' for k in COLUMNAS) + ' |',
         '| *ruido (placebo, %)* | ' + ' | '.join(f'{ruido[k]:.1f}' for k in COLUMNAS) + ' |']
    for f in farmacos:
        L.append(f'| {f} | ' + ' | '.join(celda(res[f][k], base[k], ruido[k]) for k in COLUMNAS) + ' |')
    extra = list(NIVELES) + ['CV corteza', 'beta STN']
    L += ['', 'Pir.: piramidales de la corteza; L5 ET: piramidales de proyección subcortical; N.: neuronas del núcleo '
              'modulador (sustancia negra compacta + ATV, rafe, locus coeruleus, prosencéfalo basal + septum + '
              'pedunculopontino, tuberomamilar, orexina); Purk.: células de Purkinje; Moton.: motoneuronas medulares; '
              'Simp.: preganglionares simpáticas.', '',
          '### Concentración de neuromoduladores y sincronía (cambio en %)', '',
          '| Fármaco | ' + ' | '.join(extra) + ' |', '|---|' + '---:|' * len(extra),
          '| *línea base* | ' + ' | '.join(f'{base[k]:.2f}' for k in extra) + ' |',
          '| *ruido (placebo, %)* | ' + ' | '.join(f'{ruido[k]:.1f}' for k in extra) + ' |']
    for f in farmacos:
        L.append(f'| {f} | ' + ' | '.join(celda(res[f][k], base[k], ruido[k]) for k in extra) + ' |')
    L += ['', 'Niveles: 1 = concentración tónica. «CV corteza»: coeficiente de variación de la tasa poblacional de la '
              'corteza en ventanas de 10 ms (sincronía). «beta STN»: fracción de la potencia del núcleo subtalámico '
              'entre 13 y 30 Hz. ' + NOTA_BETA, '',
          '### Qué hace cada fármaco en el modelo', '', '| Fármaco | Mecanismo |', '|---|---|']
    L += [f"| {f} | {Q.FARMACOS[f]['doc']} |" for f in farmacos]
    L.append('')

    # ------------------------------------------------------------------ B1) parkinsonismo
    lect = OrderedDict([
        ('dopamina en el putamen (nivel)', ('n', 'DA', 'putamen')),
        ('estriado · vía directa (dMSN)', ('t', 'gb.putamen.*.dMSN gb.caudate.*.dMSN')),
        ('estriado · vía indirecta (iMSN)', ('t', 'gb.putamen.*.iMSN gb.caudate.*.iMSN')),
        ('globo pálido externo', ('t', 'gb.gpe.*')),
        ('núcleo subtalámico', ('t', 'gb.stn.*')),
        ('salida: GPi y SNr', ('t', 'gb.gpi.* gb.snr.*')),
        ('tálamo motor (VA/VL)', ('t', 'tal.va.*.TC tal.vl.*.TC')),
        ('corteza motora · capa 5', ('t', 'ctx.m1.*.L5_ET ctx.premotor.*.L5_ET ctx.sma.*.L5_ET')),
        ('motoneuronas medulares', ('t', 'sal.medular.*')),
    ])

    def leer(c):
        c.avanzar(T_ESTAB)
        reg = Registro(c, {'stn': 'gb.stn.*'})
        m = c.medir(2 * T_MEDIDA)
        reg.cerrar()
        out = OrderedDict()
        for k, v in lect.items():
            out[k] = m.nivel(v[1], v[2]) if v[0] == 'n' else m.tasa(v[1])
        s = reg.tasas['stn']
        f = np.fft.rfftfreq(len(s), 0.01)
        pot = np.abs(np.fft.rfft(s - s.mean())) ** 2
        out['potencia beta del subtalámico (13-30 Hz, fracción)'] = float(pot[(f >= 13) & (f < 30)].sum() / pot[1:].sum())
        return out

    cond = OrderedDict()
    cond['sano'] = leer(B.reponer())
    otros = [leer(B.reponer(placebo=k + 1)) for k in range(2)]
    propia = {k: max(abs(pct(o[k], cond['sano'][k])) for o in otros) for k in cond['sano']}
    c = B.reponer()
    n_les = c.lesionar('gb.snc.*.DA', 0.9)
    cond['lesión del 90 % de la SNc'] = leer(c)
    c.farmaco('levodopa', 4.0)
    cond['lesión + levodopa (dosis 4)'] = leer(c)
    c.retirar_farmacos()
    c.farmaco('agonista_d2', 1.0)
    cond['lesión + agonista D2'] = leer(c)
    datos['parkinsonismo'] = dict(condiciones=cond, variacion_propia_pct=propia)
    L += ['## B1) Lesión de la sustancia negra compacta (parkinsonismo)', '',
          f'Se destruyen {n_les} neuronas dopaminérgicas (90 % de la SNc de ambos lados). Según el modelo clásico de '
          'los ganglios basales (`01-anatomia/04`), sin dopamina la vía directa (D1) pierde excitación y la indirecta '
          '(D2) se desinhibe: baja el pálido externo, sube el subtalámico y la salida inhibidora (GPi/SNr), y el tálamo '
          'motor queda frenado. La columna «±» es la variación propia de la red sana (máxima diferencia, en %, entre '
          'la medida de referencia y otras dos con distinto ruido de fondo): un cambio menor que eso no es '
          'interpretable.', '',
          '| Lectura | sano | ± (%) | ' + ' | '.join(list(cond)[1:]) + ' |', '|---|' + '---:|' * (len(cond) + 1)]
    for k in cond['sano']:
        L.append(f"| {k} | {cond['sano'][k]:.2f} | {propia[k]:.1f} | "
                 + ' | '.join(f'{cond[x][k]:.2f} ({pct(cond[x][k], cond["sano"][k]):+.0f} %)' for x in list(cond)[1:]) + ' |')
    L += ['', 'Sobre la última fila: ' + NOTA_BETA, '']
    print(f'parkinsonismo listo | {time.time() - t0:.0f} s', flush=True)

    # ------------------------------------------------------------------ B2) analgesia
    lect_d = OrderedDict([('tálamo VPL derecho', 'tal.vpl.D.TC'), ('intralaminares derechos', 'tal.il.D.TC'),
                          ('sustancia gris periacueductal derecha', 'mes.pag.D.glu'),
                          ('parabraquial derecho', 'pon.pb.D.glu'), ('locus coeruleus', 'pon.lc.*.NA')])
    cond = OrderedDict()
    for nombre, fs in (('sin fármaco', []), ('morfina', ['morfina']), ('morfina + naloxona', ['morfina', 'naloxona']),
                       ('clonidina', ['clonidina'])):
        c = B.reponer()
        for f in fs:
            c.farmaco(f)
        c.avanzar(T_ESTAB)
        cond[nombre] = ensayos(c, lambda: c.estimular('ent.dolor.I.cuerpo'), c.reposo, lect_d, n=4,
                               ms_off=500, ms_inicio=100, ms_on=400, ms_fin=300)
    datos['analgesia'] = {k: {x: dict(base=b, dolor=r, t=t) for x, (b, r, t) in v.items()} for k, v in cond.items()}
    L += ['## B2) Analgesia', '',
          'Estímulo doloroso en el hemicuerpo izquierdo (4 ensayos por condición). Se indica la tasa en reposo → con '
          'dolor (Hz) y, entre paréntesis, el aumento. La morfina actúa sobre los receptores μ (compuerta presináptica '
          'de los nociceptores y neuronas con receptor μ); la naloxona la antagoniza; la clonidina (agonista α2) actúa '
          'sobre la otra rama descendente.', '',
          '| Lectura | ' + ' | '.join(cond) + ' |', '|---|' + '---|' * len(cond)]
    for k in lect_d:
        L.append(f'| {k} | ' + ' | '.join(f'{cond[x][k][0]:.1f} → {cond[x][k][1]:.1f} ({cond[x][k][1] - cond[x][k][0]:+.1f})'
                                           for x in cond) + ' |')
    L.append('')
    print(f'analgesia lista | {time.time() - t0:.0f} s', flush=True)

    # ------------------------------------------------------------------ B3) recompensa
    lect_r = OrderedDict([('ATV · neuronas de dopamina', 'gb.vta.*.DA'), ('accumbens · dMSN', 'gb.accumbens.*.dMSN'),
                          ('accumbens · iMSN', 'gb.accumbens.*.iMSN')])
    quim_r = OrderedDict([('dopamina en el accumbens (nivel)', ('DA', 'accumbens'))])
    cond = OrderedDict()
    for nombre, fs in (('sin fármaco', []), ('cocaína', ['cocaina']), ('haloperidol', ['haloperidol']),
                       ('reserpina', ['reserpina'])):
        c = B.reponer()
        for f in fs:
            c.farmaco(f)
        c.avanzar(T_ESTAB)
        cond[nombre] = ensayos(c, lambda: c.estimular('ent.gusto.*.ganglios', grupo='dulce'), c.reposo, lect_r, n=4,
                               ms_off=600, ms_inicio=100, ms_on=500, ms_fin=1000, quimica=quim_r)
    datos['recompensa'] = {k: {x: dict(base=b, dulce=r, t=t) for x, (b, r, t) in v.items()} for k, v in cond.items()}
    L += ['## B3) Recompensa bajo fármacos', '',
          'Sabor dulce (4 ensayos por condición): reposo → durante el estímulo.', '',
          '| Lectura | ' + ' | '.join(cond) + ' |', '|---|' + '---|' * len(cond)]
    for k in list(lect_r) + list(quim_r):
        L.append(f'| {k} | ' + ' | '.join(f'{cond[x][k][0]:.2f} → {cond[x][k][1]:.2f}' for x in cond) + ' |')
    L.append('')
    suf = f'{escala:g}'
    ruta = escribir(f'farmacos_{suf}.md', '\n'.join(L))
    guardar_json(f'farmacos_{suf}.json', datos)
    print(f'Informe: {ruta} | {time.time() - t0:.0f} s reales')


if __name__ == '__main__':
    main()
