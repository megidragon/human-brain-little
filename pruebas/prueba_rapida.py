# -*- coding: utf-8 -*-
"""
Prueba rápida: ¿la red sigue sana?  (unos 2 minutos a escala 0.05)

    python pruebas/prueba_rapida.py [escala]

Usa el cerebro adulto guardado a esa escala (0.05 por omisión; si no existe lo
desarrolla) y comprueba, con márgenes amplios, las propiedades que no deberían
romperse al tocar el genoma o el motor:

  1. el genoma suma exactamente 8.000.000 de neuronas y la documentación de
     entradas y salidas coincide con él;
  2. la red nace sin sinapsis y las crea ella sola;
  3. las tasas de reposo del adulto son fisiológicas;
  4. los dos hemisferios siguen equilibrados con la homeostasis congelada;
  5. la simulación es reproducible (mismo estado + misma semilla = mismas espigas);
  6. una vía cruzada lleva la señal al lado correcto (hemicampo visual izquierdo);
  7. la química responde (cocaína, lesión de la sustancia negra, sabor dulce);
  8. el cerebelo aprende (fibra paralela emparejada con la fibra trepadora).

Termina con código 0 si todo pasa y 1 si algo falla.
"""
import os
import sys
import time

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
sys.path.insert(0, os.path.join(RAIZ, 'experimentos'))
sys.path.insert(0, RAIZ)

from comun import Banco, ensayos  # noqa: E402
from cerebro import Cerebro  # noqa: E402
from cerebro.genoma import construir_genoma  # noqa: E402

FALLOS = []


def comprobar(nombre, ok, detalle=''):
    print(f"  {'✔' if ok else '✘'} {nombre}" + (f'  ({detalle})' if detalle else ''), flush=True)
    if not ok:
        FALLOS.append(nombre)


def lineas(archivo):
    with open(os.path.join(RAIZ, 'docs', archivo), encoding='utf-8-sig') as f:
        return sum(1 for _ in f) - 1          # sin la cabecera


def genoma_y_documentacion():
    print('1 · Genoma y documentación')
    G = construir_genoma()
    pobs = list(G.pobs.values())
    total = sum(p.n for p in pobs)
    ent = sum(p.n for p in pobs if p.modo == 'fuente')
    sal = sum(p.n for p in pobs if p.rol == 'salida')
    comprobar('el genoma suma 8.000.000 de neuronas', total == 8_000_000, f'{total:,}'.replace(',', '.'))
    comprobar('todas las entradas son neuronas receptoras (fuentes)',
              all(p.modo == 'fuente' for p in pobs if p.rol == 'entrada') and
              all(p.rol == 'entrada' for p in pobs if p.modo == 'fuente'))
    comprobar('docs/entradas_neuronas.csv lista todas las neuronas de entrada',
              lineas('entradas_neuronas.csv') == ent, f'{ent} en el genoma')
    comprobar('docs/salidas_neuronas.csv lista todas las neuronas de salida',
              lineas('salidas_neuronas.csv') == sal, f'{sal} en el genoma')
    comprobar('docs/proyecciones.csv lista todas las proyecciones',
              lineas('proyecciones.csv') == len(G.proys), f'{len(G.proys)} en el genoma')
    hemis = {p.nombre.split('.')[2] for p in pobs}
    comprobar('todas las poblaciones tienen lado (I, D o línea media)', hemis <= {'I', 'D', 'M'})


def autocableado():
    print('2 · La red se cablea sola (red de 80.000 neuronas, 3 s de desarrollo)')
    c = Cerebro(escala=0.01, verbose=False)
    n0 = c.sinapsis()['total']
    comprobar('nace sin ninguna sinapsis', n0 == 0, f'{n0} sinapsis')
    c.desarrollar(3.0, informe=1e9)
    n1 = c.sinapsis()
    objetivo = int(c.red.pr_obj0.sum())
    comprobar('crea sinapsis por sí misma', n1['total'] > 0.3 * objetivo,
              f"{n1['total']:,} de un objetivo de {objetivo:,}".replace(',', '.'))
    comprobar('las crea en la corteza, el cerebelo y el resto',
              all(n1.get(d, 0) > 0 for d in ('corteza', 'cerebelo', 'resto')))


def asimetria(m, patron='tal.*.{h}.TC'):
    i, d = m.tasa(patron.format(h='I')), m.tasa(patron.format(h='D'))
    return (i - d) / max(0.1, i + d), 0.5 * (i + d)


def adulto(B):
    print('3 · Tasas de reposo del adulto')
    c = B.reponer()
    m = c.medir(3000)
    rangos = [('piramidales de la corteza', 'ctx.*.L23_IT ctx.*.L5_IT', 1.0, 6.0),
              ('tálamo de relevo', 'tal.*.TC', 3.0, 14.0),
              ('estriado (neuronas espinosas)', 'gb.*.dMSN gb.*.iMSN', 0.2, 3.0),
              ('pálido externo', 'gb.gpe.*.GABA', 30.0, 50.0),
              ('neuronas de dopamina', 'gb.snc.*.DA gb.vta.*.DA', 2.0, 7.0),
              ('células de Purkinje', 'cbl.*.purkinje', 30.0, 50.0),
              ('motoneuronas medulares', 'sal.medular.*', 1.0, 8.0)]
    for nombre, patron, lo, hi in rangos:
        v = m.tasa(patron)
        comprobar(f'{nombre} entre {lo:g} y {hi:g} Hz', lo <= v <= hi, f'{v:.2f} Hz')
    niveles = {k: m.niveles[k] for k in ('DA', '5HT', 'NA', 'ACh', 'HIS', 'ORX', 'OPI')}
    peor = max(niveles.items(), key=lambda kv: abs(kv[1] - 1.0))
    comprobar('neuromoduladores cerca de su nivel tónico (0,6-1,5)',
              all(0.6 <= v <= 1.5 for v in niveles.values()), f'el más alejado: {peor[0]} = {peor[1]:.2f}')

    print('4 · Equilibrio entre hemisferios (todo congelado, 6 s)')
    c = B.reponer()
    asim, media = [], []
    for _ in range(6):
        a, mu = asimetria(c.medir(1000))
        asim.append(abs(a)); media.append(mu)
    comprobar('asimetría del tálamo |I − D| / (I + D) < 0,25 en todas las ventanas de 1 s',
              max(asim) < 0.25, f'máx. {max(asim):.2f}')
    comprobar('la actividad global no se apaga ni se dispara', 0.5 < media[-1] / media[0] < 2.0,
              f'tálamo {media[0]:.1f} → {media[-1]:.1f} Hz')

    print('5 · Reproducibilidad')
    cuentas = []
    for _ in range(2):
        c = B.reponer()
        p0 = c.red.pop_cuenta.copy()
        c.avanzar(300)
        cuentas.append(c.red.pop_cuenta - p0)
    comprobar('dos simulaciones desde el mismo estado dan exactamente las mismas espigas',
              np.array_equal(cuentas[0], cuentas[1]), f'{int(cuentas[0].sum()):,} espigas en 300 ms'.replace(',', '.'))

    print('6 · Vía cruzada: hemicampo visual izquierdo')
    c = B.reponer()
    r = ensayos(c, lambda: c.estimular('ent.retina.I.nasal ent.retina.D.temporal'), c.reposo,
                {'geniculado lateral derecho': 'tal.lgn.D.TC', 'V1 derecha': 'ctx.v1.D.L4',
                 'V1 izquierda': 'ctx.v1.I.L4'},
                n=4, ms_on=400, ms_off=500, ms_inicio=50, ms_fin=250)
    for k in ('geniculado lateral derecho', 'V1 derecha'):
        b, v, t = r[k]
        comprobar(f'{k} responde', v > 1.3 * b and t > 2.5, f'{b:.2f} → {v:.2f} Hz, t = {t:+.1f}')
    dd = r['V1 derecha'][1] - r['V1 derecha'][0]
    di = r['V1 izquierda'][1] - r['V1 izquierda'][0]
    comprobar('la corteza visual del mismo lado responde mucho menos', di < 0.4 * dd,
              f'{di:+.2f} frente a {dd:+.2f} Hz')

    print('7 · Química')
    c = B.reponer()
    c.avanzar(500)
    base = c.medir(1500)
    c = B.reponer()
    c.farmaco('cocaina')
    c.avanzar(500)
    m = c.medir(1500)
    x = m.nivel('DA', 'putamen') / base.nivel('DA', 'putamen')
    comprobar('la cocaína sube la dopamina del estriado', x > 1.5, f'×{x:.2f}')
    d1 = m.tasa('gb.*.dMSN') / max(base.tasa('gb.*.dMSN'), 0.05)
    d2 = m.tasa('gb.*.iMSN') / max(base.tasa('gb.*.iMSN'), 0.05)
    comprobar('y con ella la vía directa (D1) frente a la indirecta (D2)', d1 > d2, f'D1 ×{d1:.2f}, D2 ×{d2:.2f}')
    c = B.reponer()
    c.lesionar('gb.snc.*.DA', 0.9)
    c.avanzar(1500)
    m = c.medir(1500)
    x = m.nivel('DA', 'putamen') / base.nivel('DA', 'putamen')
    comprobar('lesionar la sustancia negra vacía de dopamina el putamen', x < 0.5, f'×{x:.2f}')
    # 16 ensayos: en la red pequeña la dopamina del accumbens varía de un ensayo a otro casi tanto como lo que
    # la sube el sabor (el accumbens y el hipocampo, que lo excita, siguen los vaivenes de la vigilia), y con
    # 4 ensayos la t de Student quedaba a merced del azar
    c = B.reponer()
    r = ensayos(c, lambda: c.estimular('ent.gusto.*.ganglios', grupo='dulce'), c.reposo,
                {'neuronas de dopamina': 'gb.vta.*.DA gb.snc.*.DA'}, n=16, ms_on=400, ms_off=500,
                ms_inicio=50, ms_fin=250, quimica={'dopamina': ('DA', 'accumbens')})
    b, v, t = r['dopamina']
    comprobar('un sabor dulce sube la dopamina del accumbens', v > b and t > 2.0, f'{b:.2f} → {v:.2f}, t = {t:+.1f}')

    print('8 · Aprendizaje del cerebelo')

    def pf(h):
        w, _ = c.sinapsis_de(f'cbl.crusI.{h}.granulo cbl.crusII.{h}.granulo',
                             f'cbl.crusI.{h}.purkinje cbl.crusII.{h}.purkinje', regla='cerebelo')
        return w

    # Las fibras trepadoras disparan solas a 1 Hz y también deprimen algo el lado sin error, según el ruido: de -5 a
    # -17 % entre semillas, frente a -27 a -37 % con error.  Con una sola muestra el cociente va de 2 a 6: se
    # decide con la media de tres.
    muestras = []
    for k in range(3):
        c = B.reponer(aprendizaje=True, placebo=k)
        antes = {h: pf(h) for h in 'DI'}
        for _ in range(6):
            c.corriente('pon.np.I.asoc', 4.0)            # contexto -> hemisferio cerebeloso derecho (cruza)
            c.avanzar(50)
            c.corriente('bul.oliva.I.IO', 4.0)           # error: fibras trepadoras del hemisferio derecho
            c.avanzar(250)
            c.corriente('pon.np.I.asoc', 0.0)
            c.avanzar(50)
            c.corriente('bul.oliva.I.IO', 0.0)
            c.avanzar(250)
            c.corriente('pon.np.D.asoc', 4.0)            # el mismo contexto en el otro lado, sin error
            c.avanzar(300)
            c.corriente('pon.np.D.asoc', 0.0)
            c.avanzar(300)
        muestras.append([float(pf(h).mean() / antes[h].mean() - 1.0) for h in 'DI'])
    con_error, sin_error = np.mean(muestras, axis=0)
    comprobar('las fibras paralelas emparejadas con el error se deprimen',
              con_error < -0.10 and con_error < 2.0 * sin_error,
              f'emparejado {100 * con_error:+.0f} %, lado no emparejado {100 * sin_error:+.0f} %; ruidos '
              + ', '.join(f'{100 * d:+.0f}/{100 * i:+.0f}' for d, i in muestras))


def main():
    escala = float(sys.argv[1]) if len(sys.argv) > 1 else 0.05
    t0 = time.time()
    genoma_y_documentacion()
    autocableado()
    print(f'Cerebro adulto a escala {escala:g}', flush=True)
    adulto(Banco(escala, verbose=False))
    print(f'\n{"TODO CORRECTO" if not FALLOS else f"{len(FALLOS)} FALLO(S): " + "; ".join(FALLOS)}'
          f'   [{time.time() - t0:.0f} s]')
    return 1 if FALLOS else 0


if __name__ == '__main__':
    sys.exit(main())
