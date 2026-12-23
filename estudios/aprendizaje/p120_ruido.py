# -*- coding: utf-8 -*-
"""P120. ¿En qué eslabón entra el temblor de cada articulación?

Con el cuerpo suelto se apuntan, cada 10 ms, las espigas del flexor menos las del extensor de las seis articulaciones de las piernas
en cada eslabón de la cadena (Purkinje, núcleo, rojo, corteza, premotora, motoneurona).  Todo se pasa por el filtro del músculo (80 ms),
que es lo que llega a mover el hueso.  Después, para cada eslabón:

  explicado   qué parte de lo que hace se adivina con lo que hicieron los que le mandan en los 60 ms anteriores (ajuste en la mitad
              del tiempo, medido en la otra mitad)
  propio      el resto: ruido que entra ahí
  golpes      variación de la suma del grupo de un músculo en 10 ms, en veces la del azar
  grupo       neuronas por músculo y tasa
  al paso     cuánto se mueve con el ritmo del generador (dos armónicos), y cuánto por su cuenta: la limpieza es el cociente

    PLANTILLA=... CEREBRO_GUIA=... ESCALA=0.1 DISPOSITIVO=gpu python p120_ruido.py [seg=36] [practica=0] [eta=0.06] [vias=...] \\
        [cortes="sin olivares=bul.oliva.>cbl.zonas.I.nucleo:0,bul.oliva.>cbl.zonas.D.nucleo:0/..."]

cortes: después de practicar, mide otra vez con esas vías multiplicadas por ese factor (y las devuelve a su sitio)
mide=1 leccion=fija fijo=-0.25,-0.6    al medir, el brazo derecho lo sujeta el maestro en esa postura (hombro, codo): lo que tiemble la
        intención no viene de notar el brazo moverse
segs=hombro,codo leccion=pasar alfa=1    otras articulaciones, y otra lección (cerca=Q, como en p113); lados=D: solo ese lado
"""
import sys

import numpy as np

from p38_imitacion import preparar
from p113_aprende import CLAVE, Zancada, Zonas, escala_vias

from cerebro.genoma.aprendizaje import BRAZO, GUIA, ORDEN       # noqa: E402
from cerebro.genoma.salidas import SEGMENTOS                    # noqa: E402
from cerebro.genoma.tronco import musculo                       # noqa: E402
from cerebro.simulador import CICLO                             # noqa: E402
from entrenamiento.lecciones import LECCIONES                   # noqa: E402
from entrenamiento.maestro import DEDOS_ABIERTOS                # noqa: E402

SEG = ('cadera', 'rodilla', 'tobillo')
ESLABONES = [('oliva', 'bul.oliva.{c}.zonas', 'orden'), ('Purkinje', 'cbl.zonas.{h}.purkinje', 'orden'), ('núcleo', 'cbl.zonas.{h}.nucleo', 'orden'),
             ('rojo', 'mes.rojo.{c}.zonas', 'orden'), ('M1', 'ctx.m1.{c}.L5_ET', 'm1'), ('tendón', 'ent.tendon.{h}.cuerpo', 'medula'),
             ('husos', 'ent.propio.{h}.cuerpo', 'medula'), ('premotora', 'med.premotora.{h}.glu', 'orden'), ('Ia', 'med.ia.{h}.GABA', 'orden'),
             ('motoneurona', 'sal.medular.{h}.motoneuronas', 'medula')]
MANDAN = {'Purkinje': ('oliva',), 'núcleo': ('Purkinje', 'oliva'), 'rojo': ('núcleo',), 'M1': ('núcleo',), 'premotora': ('rojo', 'M1', 'tendón'),
          'motoneurona': ('premotora', 'Ia', 'husos', 'M1')}


class Fija(LECCIONES['pasar']):
    """De pie ante la mesa, con el brazo derecho en una postura que no cambia."""
    nombre, FIJO = 'fija', (-0.25, -0.6)

    def guion(self):
        while True:
            g = self.maestro.guia('fija')
            self.maestro._postura(g)
            self.maestro.tronco(g, 0.0)
            self.maestro.brazo(g, 1, *self.FIJO, 0.0, DEDOS_ABIERTOS)
            yield g


def agrupa(r, segs):
    """El grupo de cada neurona (eslabón, lado, articulación, flexor o extensor; -1: ninguno), sus números y sus tamaños."""
    grupo, n_g = {}, 0
    donde = np.full(r.n_total if hasattr(r, 'n_total') else int(r.pop_ini[-1] + r.pop_n[-1]), -1, np.int32)
    tam = []
    for nombre, plantilla, orden in ESLABONES:
        for l, h in enumerate('ID'):
            brazo = GUIA.get('prb') and nombre == 'premotora' and segs[0] in BRAZO        # las del brazo, en su propia población
            p = 'med.premotora.' + h + '.brazo' if brazo else plantilla.format(h=h, c='DI'[l])
            if p not in r.nombres:
                continue
            a, b = r.rango(p)
            x = (np.arange(b - a) + 0.5) / (b - a)
            for j, seg in enumerate(segs):
                for t, ext in enumerate((False, True)):
                    i = ORDEN.index(f"{seg}_{'extensor' if ext else 'flexor'}")
                    if GUIA.get('prb') and nombre == 'premotora':
                        capa = [m for m in ORDEN if (m.rpartition('_')[0] in BRAZO) == bool(brazo)]
                        lo, hi = capa.index(ORDEN[i]) / len(capa), (capa.index(ORDEN[i]) + 1) / len(capa)
                    else:
                        lo, hi = musculo(seg, ext) if orden == 'medula' else (i / 20.0, (i + 1) / 20.0) if orden == 'orden' else \
                            ((0.35 if ext else 0.0) + (i % 10) * 0.035, (0.35 if ext else 0.0) + (i % 10 + 1) * 0.035)
                    ii = a + np.nonzero((x >= lo) & (x < hi))[0]
                    donde[ii] = n_g
                    grupo[nombre, l, j, t] = n_g
                    tam.append(len(ii))
                    n_g += 1
    for l, h in enumerate('ID'):                                # los medios centros del generador, para saber la fase del paso
        for t, g in enumerate(('flexor', 'extensor')):
            if f'med.marcha.{h}.centro' in r.nombres:
                a, b = r.rango(f'med.marcha.{h}.centro', g)
                donde[a:b] = n_g
                grupo['centro', l, t] = n_g
                tam.append(b - a)
                n_g += 1
    return donde, grupo, np.array(tam, float)


def main(op):
    global SEG, LADOS
    LECCIONES['fija'], CLAVE['fija'] = Fija, 'movidos_por_minuto'
    Fija.FIJO = tuple(float(x) for x in op.get('fijo', '-0.25,-0.6').split(','))
    SEG, LADOS = tuple(op.get('segs', ','.join(SEG)).split(',')), tuple('ID'.index(x) for x in op.get('lados', 'ID'))
    leccion = op.get('leccion', 'pasos')
    LECCIONES['recoger'].CERCA_Q = float(op.get('cerca', 0))
    cu, s = preparar('')
    c, r = cu.c, cu.c.red
    s.rng = np.random.default_rng(101)
    escala_vias(c, op.get('vias'))
    c._golgi = c._golgi * float(op.get('golgi', 1))
    z = Zonas(c)
    if op.get('eta'):
        r.pr_eta0[z.proy] = float(op['eta'])
    donde, grupo, tam = agrupa(r, SEG)
    n_g = len(tam)
    cuentas, Q = [], []

    class Apunta:
        def muestra(self):
            t = c.t
            sls = [(t - CICLO + k) & (r.r_anillo - 1) for k in range(CICLO)]
            if c.gpu is not None:
                c.gpu.anillo_reciente(sls)
            x = np.zeros(n_g)
            for sl in sls:
                g = donde[r.anillo[sl, :r.anillo_off[sl, -1]]]
                x += np.bincount(g[g >= 0], minlength=n_g)
            cuentas.append(x)
            Q.append(s.qc[np.ix_(LADOS, [SEGMENTOS.index(x) for x in SEG])].ravel().copy())
    hecho, practica = 0.0, float(op.get('practica', 0)) * 60.0
    while hecho < practica - 1e-6:
        lec = LECCIONES[leccion](s.m, s.rng)
        lec.duracion_s = min(30.0, practica - hecho)
        hecho += s.episodio(lec, float(op.get('alfa', 1)), entrenar=True, premiar=False)['segundos']
    if op.get('cortes'):
        c.al_dia('syn_w')
    peso = r.syn_w.copy()
    for corte in ['nada'] + [x for x in op.get('cortes', '').split('/') if x]:
        nombre, _, vias_ = corte.partition('=')
        if vias_:
            escala_vias(c, vias_)
        ap = Apunta()
        cuentas.clear()
        Q.clear()
        c.registros.append(ap)
        metros = []
        for ep in range(int(round(float(op.get('seg', 36)) / 12.0))):
            lec = LECCIONES[leccion](s.m, np.random.default_rng(700 + ep))
            lec.duracion_s = 12.0
            metros.append(s.episodio(lec, float(op.get('mide', 0)), entrenar=False)[CLAVE[leccion]])
        c.registros.remove(ap)
        informe(nombre, np.array(cuentas), np.array(Q), metros, grupo, tam, op)
        if vias_:
            c.al_dia('syn_w')
            r.syn_w[:] = peso
            c.a_la_tarjeta('syn_w')


def informe(titulo, X, Q, metros, grupo, tam, op):
    hz = X / tam / (CICLO * 1e-3)
    k = np.exp(-CICLO / 80.0)

    def filtra(x):
        y = np.empty_like(x)
        a = x[0]
        for i in range(len(x)):
            a = a * k + (1 - k) * x[i]
            y[i] = a
        return y
    dif = {}
    for nombre, *_ in ESLABONES:
        if (nombre, LADOS[0], 0, 0) in grupo:
            dif[nombre] = np.stack([filtra(hz[:, grupo[nombre, l, j, 0]] - hz[:, grupo[nombre, l, j, 1]]) for l in LADOS for j in range(len(SEG))], 1)
    n = len(X) // 5 * 5
    base = None
    if ('centro', 0, 0) in grupo:                               # la fase del paso, por el generador
        R = np.stack([X[:n, grupo['centro', l, t]].reshape(-1, 5).sum(1) for l in (0, 1) for t in (0, 1)], 1)
        f = np.interp(np.arange(n) / 5.0 - 0.4, np.arange(n // 5), np.unwrap(2 * np.pi * np.nan_to_num(Zancada.fase(R), nan=0.0)))
        vale = np.isfinite(np.repeat(Zancada.fase(R), 5))
        base = np.stack([np.ones(n)] + [g(m * f) for m in (1, 2) for g in (np.cos, np.sin)], 1)

    def reparte(y):
        if base is None:
            return np.nan, y.std(0).mean()
        b, *_ = np.linalg.lstsq(base[vale], y[:n][vale], rcond=None)
        a = base[vale] @ b
        return np.sqrt((a.var(0)).mean()), np.sqrt((y[:n][vale] - a).var(0).mean())
    al, res = reparte(Q)
    print(f"== {titulo}: {len(X) * CICLO / 1000:.0f} s suelto, {CLAVE[op.get('leccion', 'pasos')]} {np.mean(metros):+.1f} ({' '.join(f'{x:+.1f}' for x in metros)}); articulaciones: al paso {al:.3f}, por su cuenta {res:.3f}, limpieza {al / res:.2f}; "
          + ' '.join(f"{seg} {Q[:, i * len(SEG) + j].mean():+.2f}±{Q[:, i * len(SEG) + j].std():.2f}" for i in range(len(LADOS)) for j, seg in enumerate(SEG)))
    if op.get('corto') == '1':
        print('     ' + '  '.join(f"{nombre} {hz[:, [grupo[nombre, l, j, t] for l in LADOS for j in range(len(SEG)) for t in (0, 1)]].mean():.1f} Hz {reparte(dif[nombre])[0] / reparte(dif[nombre])[1]:.2f}"
                                  for nombre, *_ in ESLABONES if nombre in dif and nombre not in ('tendón', 'husos')))
        return
    print(f"  {'eslabón':<12} {'grupo':>12} {'golpes':>7} {'al paso (Hz)':>13} {'por su cuenta':>14} {'limpieza':>9} {'explicado':>10} {'propio (Hz)':>12}   por mando")
    n = len(X)
    mitad = n // 2
    for nombre, *_ in ESLABONES:
        if nombre not in dif:
            continue
        gs = [grupo[nombre, l, j, t] for l in LADOS for j in range(len(SEG)) for t in (0, 1)]
        golpes = np.mean([X[:, g].std() / max(np.sqrt(X[:, g].mean()), 1e-9) for g in gs])
        y = dif[nombre][10:]
        a, b = reparte(dif[nombre])
        linea = f'  {nombre:<12} {tam[gs[0]]:4.0f} {hz[:, gs].mean():5.1f} Hz {golpes:7.1f} {a:13.2f} {b:14.2f} {a / b:9.2f}'
        man = [m for m in MANDAN.get(nombre, ()) if m in dif]
        if man:
            def ajusta(man):
                e = []
                for j in range(y.shape[1]):
                    A = np.stack([dif[m][10 - lag:n - lag, j] for m in man for lag in (0, 2, 4, 6)] + [np.ones(n - 10)], 1)
                    b, *_ = np.linalg.lstsq(A[:mitad].T @ A[:mitad] + 1e-3 * n * np.eye(A.shape[1]), A[:mitad].T @ y[:mitad, j], rcond=None)
                    res = y[mitad:, j] - A[mitad:] @ b
                    e.append((1.0 - res.var() / max(y[mitad:, j].var(), 1e-9), res.std()))
                return np.mean(e, 0)
            r2, prop = ajusta(man)
            linea += f' {r2:10.2f} {prop:12.2f}   ' + '  '.join(f'{m} {ajusta([m])[0]:.2f}' for m in man)
        print(linea)


if __name__ == '__main__':
    main(dict(a.split('=', 1) for a in sys.argv[1:]))
