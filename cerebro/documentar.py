# -*- coding: utf-8 -*-
"""
Documentación derivada del genoma (siempre fiel al código que se ejecuta).

    python -m cerebro.documentar

Escribe en docs/:
    ENTRADAS_Y_SALIDAS.md     todas las neuronas receptoras y todas las de salida
    entradas_neuronas.csv     una fila por neurona receptora
    salidas_neuronas.csv      una fila por neurona de salida
    entradas_salidas.json     poblaciones, grupos e índices (para programas)
    POBLACIONES.md            todas las poblaciones, por región del atlas
    CONEXIONES.md             resumen de las proyecciones permitidas por el genoma
    proyecciones.csv          todas las proyecciones
    TABLAS_NEUROQUIMICA.md    sustancias, núcleos liberadores, receptores y fármacos

Los índices de neurona corresponden a la escala 1 (8.000.000 de neuronas).
"""
import csv
import json
import os
from collections import OrderedDict, defaultdict

import numpy as np

from .genoma import construir_genoma
from .genoma.base import REGIONES_EXTRA, TIPOS
from .genoma import corteza as _corteza
from .red import AJUSTE, VEL_MM_MS, disposicion, tasa_activa

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(RAIZ, 'docs')

MODALIDAD = OrderedDict([
    ('olfato', 'Olfato'), ('retina', 'Visión'), ('coclea', 'Audición'), ('vestibular', 'Equilibrio'),
    ('gusto', 'Gusto'), ('tacto', 'Tacto fino'), ('propio', 'Propiocepción'), ('tendon', 'Fuerza muscular (órganos tendinosos)'), ('dolor', 'Dolor'),
    ('calor', 'Temperatura (calor)'), ('frio', 'Temperatura (frío)'), ('tacto_afectivo', 'Tacto afectivo (fibras C)'),
    ('visceral', 'Sensibilidad visceral'), ('humoral', 'Sensores humorales'),
])
SISTEMA_SAL = OrderedDict([
    ('ocular', 'Movimientos oculares'), ('masticacion', 'Masticación'), ('facial', 'Mímica facial'),
    ('faringe', 'Deglución y fonación'), ('cuello', 'Cuello y hombro'), ('lengua', 'Lengua'),
    ('medular', 'Musculatura del cuerpo'), ('respiracion', 'Respiración'),
    ('auto', 'Sistema nervioso autónomo'), ('endo', 'Salida neuroendocrina'),
])
PREFIJO = OrderedDict([
    ('ent', 'Entradas (receptores)'), ('ctx', 'Neocorteza'), ('olf', 'Sistema olfatorio'),
    ('hip', 'Hipocampo'), ('amg', 'Amígdala'), ('cla', 'Claustro'), ('tal', 'Tálamo'),
    ('gb', 'Ganglios basales, SNc y ATV'), ('prb', 'Prosencéfalo basal y septum'),
    ('epi', 'Habénula'), ('hpt', 'Hipotálamo'), ('mes', 'Mesencéfalo'), ('pon', 'Protuberancia'),
    ('bul', 'Bulbo raquídeo'), ('med', 'Médula espinal (interneuronas)'), ('cbl', 'Cerebelo'), ('sal', 'Salidas (efectores)'),
])
CORTO = OrderedDict([
    ('ent', 'Entr.'), ('ctx', 'Corteza'), ('olf', 'Olf.'), ('hip', 'Hipoc.'), ('amg', 'Amíg.'),
    ('cla', 'Claus.'), ('tal', 'Tálamo'), ('gb', 'G. bas.'), ('prb', 'Pros. b.'), ('epi', 'Habén.'),
    ('hpt', 'Hipot.'), ('mes', 'Mesenc.'), ('pon', 'Protub.'), ('bul', 'Bulbo'), ('med', 'Médula'), ('cbl', 'Cereb.'),
    ('sal', 'Salidas'),
])
LADO = {'I': 'izquierdo', 'D': 'derecho', 'M': 'línea media'}
CANAL = {'exc': 'excitadora (AMPA+NMDA)', 'inh': 'inhibidora (GABA-A)', 'inh_lenta': 'inhibidora lenta (GABA-B)',
         'nmda': 'excitadora (NMDA)', 'trepadora': 'fibra trepadora',
         'contraria': 'trepadora del músculo contrario (por interneuronas)'}
REGLA = {'fija': 'fija', 'stdp': 'hebbiana (STDP)', 'da': 'tres factores (dopamina)',
         'cerebelo': 'cerebelosa (error de la oliva)',
         'cerebelo_signo': 'cerebelosa con signo (error propio menos el del contrario)', 'inh': 'inhibitoria homeostática'}


def miles(n):
    return f'{int(round(n)):,}'.replace(',', '.')


def num(x, d=2):
    """Número con coma decimal y sin ceros sobrantes."""
    s = f'{x:.{d}f}'.rstrip('0').rstrip('.') if d else f'{x:.0f}'
    return s.replace('.', ',')


def signo(x, d=1):
    """Número con signo explícito y coma decimal (0 sin signo)."""
    return '0' if x == 0 else f'{x:+.{d}f}'.replace('.', ',').replace('-', '−')


def base(nombre):
    """ent.retina.I.nasal -> ent.retina.{h}.nasal (la línea media no cambia)."""
    p = nombre.split('.')
    if p[2] in ('I', 'D'):
        p[2] = '{h}'
    return '.'.join(p)


class Contexto:
    def __init__(self):
        self.G = G = construir_genoma()
        self.pobs, self.pop_n, self.pop_alto, self.grupos, self.pop_ini = disposicion(G, 1.0)
        self.idx = {p.nombre: i for i, p in enumerate(self.pobs)}
        self.P = G.pobs
        for p in self.pobs:
            assert p.nombre.split('.')[2] in ('I', 'D', 'M'), p.nombre
        self.sale = defaultdict(list)
        self.llega = defaultdict(list)
        for pr in G.proys:
            self.sale[pr.origen].append(pr)
            self.llega[pr.destino].append(pr)
        self.n_fuente = int(sum(self.pop_n[i] for i, p in enumerate(self.pobs) if p.modo == 'fuente'))
        self.n_din = int(sum(self.pop_n[i] for i, p in enumerate(self.pobs) if p.modo != 'eventos'))
        self.N = int(self.pop_n.sum())

    def n(self, nombre):
        return int(self.pop_n[self.idx[nombre]])

    def rango(self, nombre, grupo=None):
        i = self.idx[nombre]
        a = int(self.pop_ini[i])
        if grupo is None:
            return a, int(self.pop_ini[i + 1])
        for nom, g0, g1 in self.grupos[nombre]:
            if nom == grupo:
                return a + g0, a + g1
        raise KeyError(grupo)

    def w_efectivo(self, pr):
        if self.P[pr.destino].modo != 'dinamica':
            return pr.w
        return pr.w * {'exc': AJUSTE['g_exc'], 'nmda': AJUSTE['g_exc'], 'inh': AJUSTE['g_inh'],
                       'inh_lenta': AJUSTE['g_inh_lenta'], 'trepadora': 1.0, 'contraria': 1.0}[pr.canal]

    def sinapsis_objetivo(self, pr):
        return pr.k * self.n(pr.destino) * (pr.d[1] - pr.d[0])

    def retardo(self, pr):
        if pr.retardo is not None:
            return int(pr.retardo)
        d = float(np.linalg.norm(np.array(self.P[pr.origen].mni, float) - np.array(self.P[pr.destino].mni, float)))
        return int(max(1, min(40, round(1.0 + d / VEL_MM_MS))))


def tramo(p, a, b):
    """Nombre de los grupos que cubre el subintervalo [a, b) del eje principal."""
    if a <= 1e-9 and b >= 1.0 - 1e-9:
        return 'todos'
    if not p.grupos:
        return f'tramo {100 * a:.0f}–{100 * b:.0f} % del eje'
    g = len(p.grupos)
    out = []
    for i, nom in enumerate(p.grupos):
        lo, hi = i / g, (i + 1) / g
        ov = min(b, hi) - max(a, lo)
        if ov >= 0.99 / g:
            out.append(nom)
        elif ov > 0.01 / g:
            out.append(nom + ' (parcial)')
    return ', '.join(out) if out else f'tramo {100 * a:.0f}–{100 * b:.0f} % del eje'


def lateralidad(po, pd):
    if po.hemisferio == 'M' or pd.hemisferio == 'M':
        return 'línea media'
    return 'mismo lado' if po.hemisferio == pd.hemisferio else 'lado contrario'


def filas_de_proyecciones(X, nombre, sentido):
    """Proyecciones que salen de `nombre` ('sale') o llegan a él ('llega'),
    fundiendo las que solo difieren en el grupo del extremo documentado."""
    P = X.P
    propio = P[nombre]
    fund = OrderedDict()
    for pr in (X.sale if sentido == 'sale' else X.llega)[nombre]:
        otro = P[pr.destino if sentido == 'sale' else pr.origen]
        mio = pr.o if sentido == 'sale' else pr.d
        suyo = pr.d if sentido == 'sale' else pr.o
        clave = (otro.nombre, pr.k, pr.canal, pr.regla, round(X.w_efectivo(pr), 5), pr.via, suyo)
        fund.setdefault(clave, []).append(mio)
    filas = []
    for (otro_n, k, canal, regla, w, via, suyo), mios in fund.items():
        otro = P[otro_n]
        todos = []
        for a, b in mios:
            t = tramo(propio, a, b)
            if t == 'todos':
                todos = ['todos']
                break
            todos += [x for x in t.split(', ') if x not in todos]
        lat = lateralidad(propio, otro) if sentido == 'sale' else lateralidad(otro, propio)
        filas.append(dict(otro=otro_n, otro_tramo=tramo(otro, *suyo), lado=lat, k=k, canal=canal,
                          regla=regla, w=w, via=via or '—', grupos=', '.join(todos)))
    return filas


def _rango_txt(a, b):
    return f'{miles(a)} – {miles(b - 1)}'


# ====================================================================== entradas y salidas
def entradas_y_salidas(X):
    P, pobs = X.P, X.pobs
    ent = [p for p in pobs if p.rol == 'entrada']
    sal = [p for p in pobs if p.rol == 'salida']
    n_ent = sum(X.n(p.nombre) for p in ent)
    n_sal = sum(X.n(p.nombre) for p in sal)
    a_sal = min(X.rango(p.nombre)[0] for p in sal)
    b_sal = max(X.rango(p.nombre)[1] for p in sal)
    contiguas = (b_sal - a_sal) == n_sal
    L = []
    w = L.append
    w('# Neuronas de entrada y neuronas de salida')
    w('')
    w('> Documento generado por `python -m cerebro.documentar` a partir del genoma '
      '(`cerebro/genoma/entradas.py`, `salidas.py` y `tronco.py`). No lo edites a mano: '
      'cambia el genoma y vuelve a generarlo.')
    w('')
    w('La red se comunica con el exterior **solo** por estas neuronas:')
    w('')
    w(f'- **{miles(n_ent)} neuronas de entrada (receptoras)** en {len(ent)} poblaciones. Son fuentes de Poisson: '
      'no integran nada; el exterior fija su tasa de disparo.')
    w(f'- **{miles(n_sal)} neuronas de salida (efectoras)** en {len(sal)} poblaciones. Son neuronas dinámicas '
      'normales cuyo axón «sale» del sistema nervioso central; su tasa de disparo es la salida de la red.')
    w('')
    w('Todo lo demás (1,6 millones de neuronas dinámicas y 6,4 millones de células granulosas del cerebelo) es interno.')
    w('')
    w('## Convenciones')
    w('')
    w('- **Nombre**: `ent.<modalidad>.<lado>.<población>` y `sal.<sistema>.<lado>.<población>`. En las tablas, '
      '`{h}` significa que existe una copia izquierda (`I`) y otra derecha (`D`).')
    w('- **Lado** (`I`, `D`, `M`): en las entradas y salidas es el **lado del cuerpo o del órgano**, no el '
      'hemisferio cerebral. Los cruces (quiasma óptico, decusación de las pirámides, lemnisco medial…) los hacen '
      'las proyecciones, como en la anatomía real: por eso el tacto de la mano izquierda llega a la corteza '
      'derecha.')
    w('- **Grupo**: subdivisión funcional de una población (un músculo, una banda de frecuencia, un sabor…). '
      'Todos los grupos de una población tienen el mismo número de neuronas.')
    w('- **Índice global**: posición de la neurona en los arrays de la simulación a **escala 1** '
      f'({miles(X.N)} neuronas). A otra escala los índices cambian; se obtienen con '
      '`c.red.rango(nombre, grupo)`.')
    w('')
    w('| Bloque | Índices globales | Neuronas |')
    w('|---|---|---:|')
    w(f'| Entradas (fuentes de Poisson) | {_rango_txt(0, X.n_fuente)} | {miles(X.n_fuente)} |')
    w(f'| Neuronas dinámicas (Izhikevich) | {_rango_txt(X.n_fuente, X.n_din)} | {miles(X.n_din - X.n_fuente)} |')
    if contiguas:
        w(f'| &nbsp;&nbsp;de ellas, salidas | {_rango_txt(a_sal, b_sal)} | {miles(n_sal)} |')
    w(f'| Células granulosas del cerebelo (por eventos) | {_rango_txt(X.n_din, X.N)} | {miles(X.N - X.n_din)} |')
    w('')
    w('### Cómo se usan')
    w('')
    w('```python')
    w('from cerebro import Cerebro')
    w('c = Cerebro(escala=0.05); c.desarrollar(30); c.madurar()')
    w('')
    w("c.estimular('ent.tacto.I.cuerpo', grupo='mano')            # toda la mano izquierda, a su tasa «activa»")
    w("c.estimular('ent.gusto.*', hz=60, grupo='dulce')            # tasa explícita en Hz, ambos lados")
    w("c.estimular('ent.retina.D.nasal', grupo='ON', centro=(0.5, 0.5), radio=0.2)   # un parche de la retina")
    w("c.estimular('ent.humoral.M.sensores', factor=4, grupo='grelina_hambre')       # múltiplo de la tasa basal")
    w('c.avanzar(500)                                              # 500 ms de simulación')
    w('salidas = c.leer_salidas(500)                               # {\'sal.medular.D.motoneuronas:dedos_mano_flexor\': Hz, ...}')
    w('c.reposo()                                                  # todas las entradas a su tasa basal')
    w('```')
    w('')
    w('La **tasa basal** es la que tiene cada receptor en reposo; la **tasa activa** es la que usa '
      '`estimular` si no se le indica otra (`max(25 Hz, 4 × basal)`, con tope de 80 Hz).')
    w('')

    # ------------------------------------------------------------------ entradas
    w('## 1. Neuronas de entrada (receptoras)')
    w('')
    w('| Modalidad | Población | Órgano / primera neurona | Nervio o vía | Neuronas (I + D) | Grupos | Basal (Hz) | Activa (Hz) |')
    w('|---|---|---|---|---:|---:|---:|---:|')
    vistos = OrderedDict()
    for p in ent:
        vistos.setdefault(base(p.nombre), []).append(p)
    por_mod = defaultdict(int)
    for b, ps in vistos.items():
        p = ps[0]
        mod = MODALIDAD[p.nombre.split('.')[1]]
        tot = sum(X.n(q.nombre) for q in ps)
        por_mod[mod] += tot
        tb = p.extra['tasa_base']
        w(f"| {mod} | `{b}` | {p.doc.split(';')[0].split(':')[0].split('(')[0].strip()} | {p.via} | "
          f"{miles(tot)} | {len(p.grupos) if p.grupos else 1} | {num(tb, 1)} | {num(tasa_activa(tb), 1)} |")
    w(f'| | | | **Total** | **{miles(n_ent)}** | | | |')
    w('')
    w('Neuronas por modalidad: ' + ', '.join(f'{m} {miles(n)}' for m, n in por_mod.items()) + '.')
    w('')
    datos = dict(escala=1.0, n_total=X.N, n_entradas=n_ent, n_salidas=n_sal, entradas=[], salidas=[])
    filas_csv_ent = []
    for b, ps in vistos.items():
        p = ps[0]
        clave = p.nombre.split('.')[1]
        n = X.n(p.nombre)
        H = int(X.pop_alto[X.idx[p.nombre]])
        W = (n + H - 1) // H
        g = len(p.grupos) if p.grupos else 1
        tb = p.extra['tasa_base']
        w(f'### `{b}` — {MODALIDAD[clave].lower()}')
        w('')
        w(p.doc[0].upper() + p.doc[1:] + '.')
        w('')
        lados = ', '.join(f'{LADO[q.hemisferio]} `{q.nombre}`' for q in ps)
        w(f'- **Neuronas**: {miles(n)} por población ({lados}).')
        w(f'- **Nervio o vía de entrada**: {p.via}. **Región del atlas**: `{p.region}`.')
        w(f'- **Tasa basal** {num(tb, 1)} Hz · **tasa activa** {num(tasa_activa(tb), 1)} Hz.')
        if p.grupos:
            m = n // g
            if p.forma == 'hoja':
                w(f'- **Disposición**: {g} grupos de {miles(m)} neuronas; cada grupo es una lámina de '
                  f'{m // H} columnas × {H} filas con topografía (`centro=(x, y)` de `estimular` se refiere a '
                  'esa lámina).')
            elif p.forma == 'columna':
                w(f'- **Disposición**: {g} grupos de {miles(m)} neuronas sin orden interno (cada grupo es un '
                  'canal marcado).')
            else:
                w(f'- **Disposición**: {g} grupos de {miles(m)} neuronas en línea.')
        elif H > 1:
            w(f'- **Disposición**: una lámina de {W} columnas × {H} filas.')
        else:
            w(f'- **Disposición**: {miles(n)} neuronas en línea, sin grupos.')
        w('')
        cab = ' | '.join(f'Índices lado {q.hemisferio}' for q in ps)
        w(f'| Grupo | {cab} |')
        w('|---|' + '---|' * len(ps))
        for gn in (p.grupos or [None]):
            w(f"| {gn or '(población completa)'} | " +
              ' | '.join(_rango_txt(*X.rango(q.nombre, gn)) for q in ps) + ' |')
        w('')
        w('**Primeras sinapsis centrales** (qué poblaciones pueden recibir de estas neuronas; lateralidad '
          'respecto del lado del receptor):')
        w('')
        w('| Destino | Lateralidad | Entradas por neurona destino (k) | Peso máx. | Plasticidad | Grupos de origen | Vía |')
        w('|---|---|---:|---:|---|---|---|')
        fs = filas_de_proyecciones(X, p.nombre, 'sale')
        for f in fs:
            w(f"| `{f['otro']}` | {f['lado']} | {num(f['k'], 1)} | {num(f['w'], 3)} | {REGLA[f['regla']]} | "
              f"{f['grupos']} | {f['via']} |")
        w('')
        for q in ps:
            a, bb = X.rango(q.nombre)
            fsq = filas_de_proyecciones(X, q.nombre, 'sale')
            datos['entradas'].append(dict(
                nombre=q.nombre, modalidad=MODALIDAD[clave], lado=q.hemisferio, descripcion=q.doc, via=q.via,
                region=q.region, n=n, indice_ini=a, indice_fin=bb, forma=q.forma, filas=H,
                columnas=W, tasa_basal_hz=tb, tasa_activa_hz=tasa_activa(tb),
                grupos=[dict(nombre=gn, indice_ini=X.rango(q.nombre, gn)[0], indice_fin=X.rango(q.nombre, gn)[1])
                        for gn in (q.grupos or [])],
                destinos=[dict(destino=f['otro'], lateralidad=f['lado'], k=f['k'], peso_max=f['w'],
                               plasticidad=f['regla'], grupos_origen=f['grupos'], via=f['via']) for f in fsq]))
            s = np.arange(n)
            col, fil = s // H, s % H
            xg = (((col + 0.5) / W) * g) % 1.0
            yg = (fil + 0.5) / H
            m = n // g
            for k in range(n):
                filas_csv_ent.append((a + k, q.nombre, q.hemisferio, MODALIDAD[clave],
                                      q.grupos[k // m] if q.grupos else '', int(col[k]), int(fil[k]),
                                      f'{xg[k]:.4f}', f'{yg[k]:.4f}', tb, tasa_activa(tb), q.via))

    # ------------------------------------------------------------------ salidas
    w('## 2. Neuronas de salida (efectoras)')
    w('')
    w('Su tasa de disparo se interpreta así: en las **motoneuronas**, más disparo = más contracción del músculo '
      'de su grupo; en las **preganglionares autónomas**, más disparo = más actividad del efector (más '
      'constricción pupilar, más frecuencia cardiaca en el simpático, más frenado en el vago cardiaco…); en las '
      '**neuroendocrinas**, más disparo = más liberación de su hormona.')
    w('')
    w('| Sistema | Población | Tipo | Nervio o vía de salida | Neuronas (I + D) | Grupos | Tasa de reposo (Hz) |')
    w('|---|---|---|---|---:|---:|---:|')
    vistos_s = OrderedDict()
    for p in sal:
        vistos_s.setdefault(base(p.nombre), []).append(p)
    por_sis = defaultdict(int)
    for b, ps in vistos_s.items():
        p = ps[0]
        sis = SISTEMA_SAL[p.nombre.split('.')[1]]
        tot = sum(X.n(q.nombre) for q in ps)
        por_sis[sis] += tot
        t = TIPOS[p.tipo]
        w(f"| {sis} | `{b}` | {t.doc.split('(')[0].strip()} | {p.via} | {miles(tot)} | "
          f"{len(p.grupos) if p.grupos else 1} | {num(p.tasa if p.tasa is not None else t.tasa, 1)} |")
    w(f'| | | | **Total** | **{miles(n_sal)}** | | |')
    w('')
    w('Neuronas por sistema: ' + ', '.join(f'{m} {miles(n)}' for m, n in por_sis.items()) + '.')
    w('')
    filas_csv_sal = []
    for b, ps in vistos_s.items():
        p = ps[0]
        clave = p.nombre.split('.')[1]
        n = X.n(p.nombre)
        g = len(p.grupos) if p.grupos else 1
        t = TIPOS[p.tipo]
        tasa = p.tasa if p.tasa is not None else t.tasa
        w(f'### `{b}` — {SISTEMA_SAL[clave].lower()}')
        w('')
        w(p.doc[0].upper() + p.doc[1:] + '.')
        w('')
        lados = ', '.join(f'{LADO[q.hemisferio]} `{q.nombre}`' for q in ps)
        w(f'- **Neuronas**: {miles(n)} por población ({lados}).')
        w(f'- **Tipo celular**: `{p.tipo}` — {t.doc}. Tasa de reposo que busca la homeostasis: {num(tasa, 1)} Hz.')
        if p.homeostasis == 0.0:
            w('- **Homeostasis**: ninguna en el adulto (el desarrollo calibra su punto de trabajo y se queda así), para '
              'que pueda sostener durante horas el tono que le piden (frío, fiebre).')
        elif p.homeostasis != 1.0:
            w(f'- **Homeostasis**: {num(1.0 / p.homeostasis, 0)} veces más lenta que la del resto de la red, para que '
              'pueda sostener durante horas el tono que le piden (frío, fiebre).')
        w(f'- **Nervio o vía de salida**: {p.via}. **Región del atlas**: `{p.region}`.')
        if p.grupos:
            w(f'- **Disposición**: {g} grupos de {miles(n // g)} neuronas (un grupo por efector).')
        w('')
        cab = ' | '.join(f'Índices lado {q.hemisferio}' for q in ps)
        w(f'| Grupo | {cab} |')
        w('|---|' + '---|' * len(ps))
        for gn in (p.grupos or [None]):
            w(f"| {gn or '(población completa)'} | " +
              ' | '.join(_rango_txt(*X.rango(q.nombre, gn)) for q in ps) + ' |')
        w('')
        w(f'**Aferencias** (qué poblaciones pueden gobernar a `{p.nombre}`; lateralidad respecto del lado de la salida):')
        w('')
        w('| Origen | Lateralidad | Entradas por neurona (k) | Tipo de sinapsis | Peso máx. | Plasticidad | Grupos de salida que la reciben | Vía |')
        w('|---|---|---:|---|---:|---|---|---|')
        for f in filas_de_proyecciones(X, p.nombre, 'llega'):
            orig = f"`{f['otro']}`" + (f" ({f['otro_tramo']})" if f['otro_tramo'] != 'todos' else '')
            w(f"| {orig} | {f['lado']} | {num(f['k'], 1)} | {CANAL[f['canal']]} | {num(f['w'], 3)} | "
              f"{REGLA[f['regla']]} | {f['grupos']} | {f['via']} |")
        w('')
        for q in ps:
            a, bb = X.rango(q.nombre)
            fsq = filas_de_proyecciones(X, q.nombre, 'llega')
            datos['salidas'].append(dict(
                nombre=q.nombre, sistema=SISTEMA_SAL[clave], lado=q.hemisferio, descripcion=q.doc, via=q.via,
                region=q.region, tipo=q.tipo, n=n, indice_ini=a, indice_fin=bb, tasa_reposo_hz=tasa,
                grupos=[dict(nombre=gn, indice_ini=X.rango(q.nombre, gn)[0], indice_fin=X.rango(q.nombre, gn)[1])
                        for gn in (q.grupos or [])],
                aferencias=[dict(origen=f['otro'], tramo_origen=f['otro_tramo'], lateralidad=f['lado'], k=f['k'],
                                 canal=f['canal'], peso_max=f['w'], plasticidad=f['regla'],
                                 grupos_destino=f['grupos'], via=f['via']) for f in fsq]))
            m = n // g
            for k in range(n):
                filas_csv_sal.append((a + k, q.nombre, q.hemisferio, SISTEMA_SAL[clave],
                                      q.grupos[k // m] if q.grupos else '', k % m, q.tipo, tasa, q.via))

    w('## 3. Salidas químicas internas (no son neuronas de salida)')
    w('')
    w('Las neuronas moduladoras (dopamina, serotonina, noradrenalina, acetilcolina, histamina, orexina, péptidos) '
      'tampoco hacen sinapsis rápidas: liberan su transmisor «por volumen» sobre regiones enteras. No salen del '
      'encéfalo, así que no cuentan como salidas, pero su nivel se puede leer con `c.q.nivel(\'DA\', \'accumbens\')` '
      'o `c.q.niveles()`. Están descritas en `NEUROQUIMICA.md` y `TABLAS_NEUROQUIMICA.md`. Algunas neuronas de '
      'salida neuroendocrinas cierran además un bucle humoral: la CRH eleva el cortisol (`CORT`), la pineal la '
      'melatonina (`MEL`), y la oxitocina y la vasopresina tienen también liberación central.')
    w('')
    w('## 4. Ficheros por neurona')
    w('')
    w(f'- `entradas_neuronas.csv`: {miles(len(filas_csv_ent))} filas, una por neurona receptora '
      '(índice global, población, lado, modalidad, grupo, columna, fila, posición x-y dentro del grupo, tasas, vía).')
    w(f'- `salidas_neuronas.csv`: {miles(len(filas_csv_sal))} filas, una por neurona de salida '
      '(índice global, población, lado, sistema, grupo, posición en el grupo, tipo, tasa de reposo, vía).')
    w('- `entradas_salidas.json`: las mismas poblaciones con sus grupos, rangos de índices, destinos y aferencias.')
    w('')
    assert len(filas_csv_ent) == n_ent and len(filas_csv_sal) == n_sal
    os.makedirs(DOCS, exist_ok=True)
    with open(os.path.join(DOCS, 'ENTRADAS_Y_SALIDAS.md'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(L))
    with open(os.path.join(DOCS, 'entradas_neuronas.csv'), 'w', encoding='utf-8-sig', newline='') as f:
        c = csv.writer(f)
        c.writerow(['indice_global', 'poblacion', 'lado', 'modalidad', 'grupo', 'columna', 'fila',
                    'x_en_grupo', 'y_en_grupo', 'tasa_basal_hz', 'tasa_activa_hz', 'via'])
        c.writerows(filas_csv_ent)
    with open(os.path.join(DOCS, 'salidas_neuronas.csv'), 'w', encoding='utf-8-sig', newline='') as f:
        c = csv.writer(f)
        c.writerow(['indice_global', 'poblacion', 'lado', 'sistema', 'grupo', 'posicion_en_grupo', 'tipo',
                    'tasa_reposo_hz', 'via'])
        c.writerows(filas_csv_sal)
    with open(os.path.join(DOCS, 'entradas_salidas.json'), 'w', encoding='utf-8') as f:
        json.dump(datos, f, ensure_ascii=False, indent=1)
    return n_ent, n_sal


# ====================================================================== poblaciones
def poblaciones(X):
    P, pobs = X.P, X.pobs
    L = []
    w = L.append
    w('# Poblaciones de la red')
    w('')
    w('> Documento generado por `python -m cerebro.documentar` a partir del genoma. Recuentos a escala 1.')
    w('')
    tot = defaultdict(int)
    for p in pobs:
        tot[p.nombre.split('.')[0]] += X.n(p.nombre)
    w(f'**{miles(X.N)} neuronas** en **{len(pobs)} poblaciones** de {len({p.region for p in pobs})} regiones '
      '(identificadores del atlas 3D del proyecto, `web/js/data/SCHEMA.md`).')
    w('')
    w('| División | Prefijo | Neuronas | % | Poblaciones |')
    w('|---|---|---:|---:|---:|')
    for pre, nom in PREFIJO.items():
        k = sum(1 for p in pobs if p.nombre.startswith(pre + '.'))
        w(f'| {nom} | `{pre}.` | {miles(tot[pre])} | {num(100.0 * tot[pre] / X.N, 2)} | {k} |')
    w(f'| **Total** | | **{miles(X.N)}** | 100 | {len(pobs)} |')
    w('')
    w('El reparto sigue la base de conocimiento (`02-celular/01`): el cerebelo tiene el 80 % de las neuronas '
      '(69 de 86 mil millones) y la corteza cerebral el 19 %. Los núcleos pequeños (locus coeruleus, rafe, '
      'sustancia negra, hipotálamo, tronco) están **sobrerrepresentados** a propósito: a 1/10 000 de la escala '
      'real se quedarían con una o dos neuronas y no podrían funcionar como población. También lo están las '
      'células de Purkinje respecto de las granulosas.')
    w('')
    # ---- tipos celulares
    w('## Tipos celulares')
    w('')
    usados = defaultdict(int)
    for p in pobs:
        usados[p.tipo] += X.n(p.nombre)
    w('| Tipo | Descripción | Signo | Transmisor | a, b, c, d (Izhikevich) | Tasa objetivo (Hz) | Homeostasis | Neuronas |')
    w('|---|---|---|---|---|---:|---|---:|')
    for t in TIPOS.values():
        if not usados[t.nombre]:
            continue
        signo = {1: 'excitadora', -1: 'inhibidora', 0: 'por volumen / efectora'}[t.signo]
        hom = 'intrínseca (marcapasos)' if t.homeo == 'intrinseca' else 'escalado sináptico'
        if t.nombre == 'RECEPTOR':
            abcd, hom, tasa = '— (fuente de Poisson)', '—', '—'
        elif t.nombre == 'GRANULO_CB':
            abcd, tasa = '— (integrador por eventos)', num(t.tasa, 1)
            hom = 'escala de población'
        else:
            abcd, tasa = ', '.join(num(x, 3) for x in t.abcd), num(t.tasa, 1)
        w(f'| `{t.nombre}` | {t.doc} | {signo} | {t.transmisor} | {abcd} | {tasa} | {hom} | {miles(usados[t.nombre])} |')
    w('')
    lentas = [p for p in pobs if p.homeostasis != 1.0]
    if lentas:
        w('**Homeostasis lenta o ninguna.** En el adulto la homeostasis de la red tarda del orden de un minuto en '
          'devolver cada neurona a su tasa objetivo, y con eso borra cualquier respuesta sostenida. Las poblaciones que '
          'regulan la temperatura tienen que sostener su respuesta durante horas (un escalofrío, una fiebre): en el '
          'adulto no tienen homeostasis (el desarrollo calibra su punto de trabajo y se queda así). La necesidad social '
          'la tiene más lenta, porque una soledad dura horas (parámetro `homeostasis` de la población; valores '
          'elegidos):')
        w('')
        w('| Población | Qué es | Velocidad de su homeostasis |')
        w('|---|---|---:|')
        vistos = set()
        for p in lentas:
            clave = p.nombre.replace('.I.', '.{h}.').replace('.D.', '.{h}.')
            if clave in vistos:
                continue
            vistos.add(clave)
            w(f'| `{clave}` | {p.doc} | {"ninguna" if p.homeostasis == 0.0 else "× " + num(p.homeostasis, 2)} |')
        w('')
    # ---- corteza
    w('## Neocorteza')
    w('')
    w('36 áreas × 2 hemisferios × 9 poblaciones (microcircuito canónico). Neuronas **por hemisferio**:')
    w('')
    capas = [c for c, _ in _corteza.CAPAS]
    w('| Área (`ctx.<área>.{h}.<población>`) | Descripción | Tipo laminar | Nivel | Red (I / D) | ' +
      ' | '.join(capas) + ' | Total |')
    w('|---|---|---|---:|---|' + '---:|' * (len(capas) + 1))
    for a, (peso, lam, nivel, red_i, red_d, doc) in _corteza.AREAS.items():
        ns = [X.n(f'ctx.{a}.I.{c}') for c in capas]
        red = red_i if red_i == red_d else f'{red_i} / {red_d}'
        w(f'| `{a}` | {doc} | {lam} | {num(nivel, 1)} | {red} | ' + ' | '.join(miles(x) for x in ns) +
          f' | {miles(sum(ns))} |')
    w('')
    w('Tipo laminar: `konio` (koniocorteza sensorial primaria, L4 gruesa), `gran` (granular), `disgr` '
      '(disgranular), `agran` (agranular, sin L4 apreciable). Nivel jerárquico de Mesulam: 1 primaria, 2 unimodal, '
      '3 heteromodal, 4 paralímbica, 5 límbica; decide qué conexiones entre áreas son ascendentes o descendentes.')
    w('')
    # ---- resto, por prefijo
    for pre, nom in PREFIJO.items():
        if pre in ('ctx', 'ent', 'sal'):
            continue
        w(f'## {nom}')
        w('')
        w('| Población | Región del atlas | Tipo | Neuronas por lado | Total | Tasa objetivo (Hz) | Descripción |')
        w('|---|---|---|---:|---:|---:|---|')
        vistos = OrderedDict()
        for p in pobs:
            if p.nombre.startswith(pre + '.'):
                vistos.setdefault(base(p.nombre), []).append(p)
        for b, ps in vistos.items():
            p = ps[0]
            t = TIPOS[p.tipo]
            n1 = X.n(p.nombre)
            w(f"| `{b}` | `{p.region}` | `{p.tipo}` | {miles(n1)} | {miles(sum(X.n(q.nombre) for q in ps))} | "
              f"{num(p.tasa if p.tasa is not None else t.tasa, 1)} | {p.doc or t.doc} |")
        w('')
    w('## Entradas y salidas')
    w('')
    w('Descritas neurona a neurona en `ENTRADAS_Y_SALIDAS.md`.')
    w('')
    w('## Regiones que no existen como malla en el atlas 3D')
    w('')
    for r, d in REGIONES_EXTRA.items():
        w(f'- `{r}`: {d}.')
    w('')
    with open(os.path.join(DOCS, 'POBLACIONES.md'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(L))


# ====================================================================== conexiones
def conexiones(X):
    G, P = X.G, X.P
    L = []
    w = L.append
    tot = sum(X.sinapsis_objetivo(pr) for pr in G.proys)
    w('# Conexiones permitidas por el genoma')
    w('')
    w('> Documento generado por `python -m cerebro.documentar`. Cifras a escala 1.')
    w('')
    w('El genoma **no contiene ninguna sinapsis**: solo declara qué poblaciones pueden conectarse, con cuántas '
      'entradas por neurona destino (`k`), con qué topografía y con qué regla de plasticidad. Las sinapsis las '
      'crea la propia red durante el desarrollo (crecimiento dependiente de la actividad y poda).')
    w('')
    w(f'- Proyecciones permitidas: **{miles(len(G.proys))}**.')
    w(f'- Sinapsis del adulto si todas alcanzan su objetivo: **{miles(tot)}** '
      f'({num(tot / X.N, 1)} por neurona).')
    w('')
    por_regla = defaultdict(lambda: [0, 0.0])
    por_canal = defaultdict(lambda: [0, 0.0])
    for pr in G.proys:
        s = X.sinapsis_objetivo(pr)
        por_regla[pr.regla][0] += 1
        por_regla[pr.regla][1] += s
        por_canal[pr.canal][0] += 1
        por_canal[pr.canal][1] += s
    w('| Regla de plasticidad | Proyecciones | Sinapsis objetivo | % |')
    w('|---|---:|---:|---:|')
    for r, (k, s) in sorted(por_regla.items(), key=lambda x: -x[1][1]):
        w(f'| {REGLA[r]} | {miles(k)} | {miles(s)} | {num(100 * s / tot, 1)} |')
    w('')
    w('| Tipo de sinapsis | Proyecciones | Sinapsis objetivo | % |')
    w('|---|---:|---:|---:|')
    for r, (k, s) in sorted(por_canal.items(), key=lambda x: -x[1][1]):
        w(f'| {CANAL[r]} | {miles(k)} | {miles(s)} | {num(100 * s / tot, 1)} |')
    w('')
    # ---- matriz entre divisiones
    pres = list(PREFIJO)
    M = np.zeros((len(pres), len(pres)))
    for pr in G.proys:
        M[pres.index(pr.origen.split('.')[0]), pres.index(pr.destino.split('.')[0])] += X.sinapsis_objetivo(pr)
    w('## Quién habla con quién (miles de sinapsis objetivo)')
    w('')
    w('Filas: origen. Columnas: destino. «·» = sin conexión directa.')
    w('')
    w('| Origen \\ Destino | ' + ' | '.join(CORTO[p] for p in pres if p != 'ent') + ' |')
    w('|---|' + '---:|' * (len(pres) - 1))
    for i, p in enumerate(pres):
        if p == 'sal':
            continue
        celdas = []
        for j, q in enumerate(pres):
            if q == 'ent':
                continue
            v = M[i, j] / 1000.0
            celdas.append('·' if v == 0 else (num(v, 1) if v < 10 else miles(v)))
        w(f'| **{PREFIJO[p]}** | ' + ' | '.join(celdas) + ' |')
    w('')
    w('Las neuronas de salida y las moduladoras no tienen fila propia de sinapsis: las primeras proyectan fuera '
      'del encéfalo y las segundas actúan por volumen (ver `TABLAS_NEUROQUIMICA.md`).')
    w('')
    # ---- por vía
    vias = defaultdict(lambda: [0, 0.0, set(), set()])
    for pr in G.proys:
        v = vias[pr.via or '(sin nombre: conexión local o corta)']
        v[0] += 1
        v[1] += X.sinapsis_objetivo(pr)
        v[2].add(P[pr.origen].region)
        v[3].add(P[pr.destino].region)
    w('## Por vía o tracto')
    w('')
    w('El campo `via` de cada proyección es el identificador del tracto en el atlas (`corpus_callosum`, '
      '`arcuate`, `fornix`…) o, si no hay malla, su nombre anatómico.')
    w('')
    w('| Vía | Proyecciones | Sinapsis objetivo | Regiones de origen | Regiones de destino |')
    w('|---|---:|---:|---|---|')

    def lista(s):
        s = sorted(s)
        return ', '.join(s) if len(s) <= 6 else ', '.join(s[:6]) + f'… ({len(s)})'
    for nom, (k, s, ro, rd) in sorted(vias.items(), key=lambda x: -x[1][1]):
        w(f'| {nom} | {miles(k)} | {miles(s)} | {lista(ro)} | {lista(rd)} |')
    w('')
    w('La lista completa, proyección a proyección, está en `proyecciones.csv`.')
    w('')
    with open(os.path.join(DOCS, 'CONEXIONES.md'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(L))
    with open(os.path.join(DOCS, 'proyecciones.csv'), 'w', encoding='utf-8-sig', newline='') as f:
        c = csv.writer(f)
        c.writerow(['origen', 'destino', 'region_origen', 'region_destino', 'lateralidad', 'k_entradas_por_neurona',
                    'sinapsis_objetivo', 'canal', 'regla', 'peso_max', 'peso_inicial', 'sigma_topografia',
                    'tramo_origen', 'tramo_destino', 'retardo_ms', 'tasa_aprendizaje', 'via'])
        for pr in G.proys:
            po, pd = P[pr.origen], P[pr.destino]
            g = X.w_efectivo(pr) / pr.w
            c.writerow([pr.origen, pr.destino, po.region, pd.region, lateralidad(po, pd), pr.k,
                        int(round(X.sinapsis_objetivo(pr))), pr.canal, pr.regla, round(pr.w * g, 5),
                        round(pr.w0 * g, 5), pr.sigma, tramo(po, *pr.o), tramo(pd, *pr.d), X.retardo(pr),
                        pr.eta, pr.via])
    return len(G.proys), tot


# ====================================================================== neuroquímica
def neuroquimica(X):
    Q = X.G.quimica
    P = X.P
    import fnmatch
    L = []
    w = L.append
    w('# Tablas neuroquímicas')
    w('')
    w('> Documento generado por `python -m cerebro.documentar` a partir de `cerebro/genoma/quimica.py`. '
      'La explicación del modelo está en `NEUROQUIMICA.md`.')
    w('')
    w('## Sustancias de transmisión por volumen')
    w('')
    w('| Clave | Sustancia | Aclaramiento τ (ms) | Núcleos que la liberan | Neuronas liberadoras |')
    w('|---|---|---:|---|---:|')
    for s, d in Q.SUSTANCIAS.items():
        pats = [pat for sus, pat, _, _ in Q.LIBERACION if sus == s]
        n = sum(X.n(nm) for pat in pats for nm in P if fnmatch.fnmatchcase(nm, pat))
        w(f"| `{s}` | {d['nombre']} | {miles(d['tau'])} | {', '.join(f'`{p}`' for p in pats)} | {miles(n)} |")
    w('')
    w('## Inervación: qué núcleo libera sobre qué regiones')
    w('')
    w('Densidad 1 = inervación máxima. `ipsi`: cada hemisferio inerva su propio lado; `bi`: bilateral.')
    w('')
    w('| Sustancia | Origen | Lateralidad | Regiones (densidad) |')
    w('|---|---|---|---|')
    for s, pat, lat, regs in Q.LIBERACION:
        txt = ', '.join(f'{r} {num(d, 2)}' for r, d in sorted(regs.items(), key=lambda x: -x[1]))
        w(f'| `{s}` | `{pat}` | {lat} | {txt} |')
    w('')
    w('Grupos de regiones: ' + '; '.join(f'**{g}** = {", ".join(rs)}' for g, rs in Q.GRUPOS_REGION.items()) +
      '; **TODO** = todas las regiones.')
    w('')
    w('## Receptores')
    w('')
    w('`K`: concentración de semiactivación (1 = nivel tónico). `I`: corriente sobre la neurona a activación '
      'completa (unidades de Izhikevich; + excita, − inhibe). `gan`: cambio de la ganancia sináptica.')
    w('')
    w('| Receptor | Sustancia | K | I | gan | Activación tónica | Descripción |')
    w('|---|---|---:|---:|---:|---:|---|')
    for r, d in Q.RECEPTORES.items():
        w(f"| `{r}` | `{d['sus']}` | {num(d['K'], 2)} | {signo(d['I'], 1)} | {signo(d['gan'], 2)} | "
          f"{num(1.0 / (1.0 + d['K']), 2)} | {d['doc']} |")
    w('')
    w('(Activación tónica para una región con densidad de inervación 1.)')
    w('')
    w('## Perfil de receptores de cada clase celular')
    w('')
    clases = defaultdict(list)
    for t in TIPOS.values():
        clases[t.clase].append(t.nombre)
    w('| Clase | Tipos celulares | Receptores (densidad relativa) |')
    w('|---|---|---|')
    for c, d in Q.PERFIL.items():
        txt = ', '.join(f'{r} {num(v, 2)}' for r, v in d.items()) or '—'
        w(f"| `{c}` | {', '.join(f'`{x}`' for x in clases.get(c, []))} | {txt} |")
    w('')
    w('## Modulación presináptica')
    w('')
    w('| Vía (origen) | Receptor | Coeficiente |')
    w('|---|---|---:|')
    for pat, r, c in Q.PRESINAPTICA:
        w(f'| `{pat}` | `{r}` | {signo(c, 2)} |')
    w('')
    w('Ganancia de la vía = 1 + Σ coeficiente × cambio relativo de la activación del receptor en el '
      'compartimento del terminal, acotada a [0,1; 2].')
    w('')
    w('## Fármacos')
    w('')
    w('`c.farmaco(nombre, dosis)`; dosis 1 = efecto de la tabla. `recaptación ×n`: el aclaramiento es n veces '
      'más lento; `liberación ×n`; `agonista +n`: ocupación añadida en unidades de K; `antagonista ×n`: '
      'factor competitivo sobre K.')
    w('')
    w('| Fármaco | Mecanismo | Parámetros |')
    w('|---|---|---|')
    for f, d in Q.FARMACOS.items():
        par = []
        for s, x in d.get('recaptacion', {}).items():
            par.append(f'recaptación {s} ×{num(x, 2)}')
        for s, x in d.get('liberacion', {}).items():
            par.append(f'liberación {s} ×{num(x, 2)}')
        for s, x in d.get('agonista', {}).items():
            par.append(f'agonista {s} +{num(x, 2)}')
        for s, x in d.get('antagonista', {}).items():
            par.append(f'antagonista {s} ×{num(x, 2)}')
        if 'gaba_a' in d:
            par.append(f"conductancia GABA-A ×{num(d['gaba_a'], 2)}")
        if 'nmda' in d:
            par.append(f"conductancia NMDA ×{num(d['nmda'], 2)}")
        w(f"| `{f}` | {d['doc']} | {'; '.join(par)} |")
    w('')
    w('## No modelado')
    w('')
    w(Q.NO_MODELADO[0].upper() + Q.NO_MODELADO[1:])
    w('')
    with open(os.path.join(DOCS, 'TABLAS_NEUROQUIMICA.md'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(L))


def main():
    X = Contexto()
    n_ent, n_sal = entradas_y_salidas(X)
    poblaciones(X)
    n_pr, n_sin = conexiones(X)
    neuroquimica(X)
    print(f'Documentación generada en {DOCS}: {miles(n_ent)} neuronas de entrada, {miles(n_sal)} de salida, '
          f'{len(X.pobs)} poblaciones, {miles(n_pr)} proyecciones, {miles(n_sin)} sinapsis objetivo.')


if __name__ == '__main__':
    main()
