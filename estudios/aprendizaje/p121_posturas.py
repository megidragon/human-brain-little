# -*- coding: utf-8 -*-
"""P121. Qué parte de cada lección sabe ya el cerebro: fase a fase, lo que pide el maestro y lo que haría él.

Tras practicar una lección, la repite sin aprender de dos maneras y apunta en cada tic la fase del guion, el ángulo que pide el
maestro y la intención del cerebro:
- «llevado»: el maestro mueve el cuerpo.  Dice si el cerebro sabe qué toca cuando el cuerpo está donde debe.
- «suelto»: el cuerpo hace lo que el cerebro quiere.  Dice si, además, llega a esos sitios por su cuenta.

    PLANTILLA=... CEREBRO_GUIA=... python p121_posturas.py leccion=comer [minutos=3] [eta=0.06] [alfa=1] [seg=40] [trozo=30]

De cada articulación que cuenta en la lección: maestro -> llevado / suelto.  Debajo, la correlación en el tiempo entre lo que pide
el maestro y la intención («llevado»), que es lo que se puede aprender con el cuerpo en su sitio.

ayuda=U:E:L empieza=M   el maestro solo ayuda cuando el alumno se equivoca (sesion.Ayuda), tras M minutos llevado según «alfas»
alfas=1:2,0.5:1      en vez de alfa y minutos: tramos de α:minutos, o de α:minutos:eta
adapta=0.9:10        la oliva se acostumbra al error que no cambia: descuenta 0,9 de su media de los últimos 10 s (Sesion.adapta)
cerca=Q              en «recoger» y «pasar», el maestro sin guion (lecciones.Recoger.CERCA_Q)
cadena=codo,hombro   además, fase a fase, los Hz de cada eslabón (flexor/extensor) de esas articulaciones del lado derecho (lado=I: izquierdo)
"""
import sys

import numpy as np

from p38_imitacion import preparar
from p113_aprende import CLAVE, Zonas, escala_vias, cambia_plazo
from p117_eslabones import CADENA

from cerebro.genoma.aprendizaje import ORDEN                   # noqa: E402

from cerebro.genoma.salidas import SEGMENTOS                   # noqa: E402
from cerebro.genoma.tronco import musculo                      # noqa: E402
from entrenamiento.lecciones import LECCIONES                  # noqa: E402
from entrenamiento import sesion                               # noqa: E402
from entrenamiento.sesion import Ayuda                         # noqa: E402


def eslabones(r, segs, h):
    """{(eslabón, articulación, 0 flexor / 1 extensor): neuronas} de las articulaciones `segs` del lado `h`."""
    ids = {}
    for nombre, plantilla, orden, _ in CADENA:
        p = plantilla.format(h=h, c='DI'['ID'.index(h)])
        if p not in r.nombres:
            continue
        a, b = r.rango(p)
        x = (np.arange(b - a) + 0.5) / (b - a)
        for seg in segs:
            for t, ext in enumerate((False, True)):
                i = ORDEN.index(f"{seg}_{'extensor' if ext else 'flexor'}")
                lo, hi = musculo(seg, ext) if orden == 'medula' else (i / 20.0, (i + 1) / 20.0) if orden == 'orden' else \
                    ((0.35 if ext else 0.0) + (i % 10) * 0.035, (0.35 if ext else 0.0) + (i % 10 + 1) * 0.035)
                ids[nombre, seg, t] = a + np.nonzero((x >= lo) & (x < hi))[0]
    return ids


class Mira:
    """Apunta cada tic la fase, lo que pide el maestro y la intención del cerebro."""

    def __init__(self, s, ids=None):
        self.s, self.filas, self.fase, self.si = s, [], '', False
        self.ids, self.cuentas, self.ultima = ids or {}, [], None
        c, suavizar, errores = s.cu.c, s._suavizar, s._errores

        def _suavizar(g):
            self.fase = g.fase
            suavizar(g)

        def _errores(*a):
            if self.si:
                self.filas.append((self.fase, np.concatenate([s._g_q.ravel(), s._g_cab, [s._g_boca]]),
                                   np.concatenate([s.qc.ravel(), s.cab_c, [s.mand]]), s.q_ejec.ravel().copy()))
                if self.ids:
                    c.al_dia('cuenta')
                    n = np.array([c.red.cuenta[i].mean() for i in self.ids.values()], float)
                    self.cuentas.append((n - self.ultima) / 0.05 if self.ultima is not None else n * 0.0)
                    self.ultima = n
            return errores(*a)
        s._suavizar, s._errores = _suavizar, _errores

    def corre(self, lec, alfa):
        self.filas, self.si, self.cuentas, self.ultima = [], True, [], None
        r = self.s.episodio(lec, alfa, entrenar=False)
        self.si = False
        return r, [f[0] for f in self.filas], np.array([f[1] for f in self.filas]), np.array([f[2] for f in self.filas]), np.array(self.cuentas)


def nombres_zona(z, i):
    """Los nombres de las dos microzonas (flexor y extensor) de la articulación i (0-9 izquierda, 10-19 derecha)."""
    return [n for t in ('flexor', 'extensor') for n in z.nombres if SEGMENTOS[i % 10] + '_' + t in n and ('ID'[i // 10] in n.replace(SEGMENTOS[i % 10] + '_' + t, ''))]


def main(op):
    cu, s = preparar('')
    escala_vias(cu.c, op.get('vias'))
    cu.c._golgi = cu.c._golgi * float(op.get('golgi', 1))
    cambia_plazo(cu.c, op.get('plazo'))
    if op.get('kguia'):                                         # lo deprisa que lleva el cuerpo el maestro (parte de lo que falta, por tic)
        sesion.K_GUIA = float(op['kguia'])
    s.rng = np.random.default_rng(int(op.get('semilla', 1)) * 101)
    ids = eslabones(cu.c.red, op['cadena'].split(','), op.get('lado', 'D')) if op.get('cadena') else {}
    LECCIONES['recoger'].CERCA_Q = float(op.get('cerca', LECCIONES['recoger'].CERCA_Q))        # y «pasar», que lo hereda
    z, m = Zonas(cu.c), Mira(s, ids)
    nombre, minutos, seg, trozo = op['leccion'], float(op.get('minutos', 3)), float(op.get('seg', 40)), float(op.get('trozo', 30))
    if op.get('control') == '1':
        cu.c.red.pr_eta0[z.proy] = cu.c.red.pr_eta[z.proy] = 0.0
    elif op.get('eta'):
        cu.c.red.pr_eta0[z.proy] = float(op['eta'])
    if op.get('adapta'):
        s.adapta = tuple(map(float, op['adapta'].split(':')))
    plan = [tuple(map(float, x.split(':'))) for x in op.get('alfas', f"{op.get('alfa', 1)}:{minutos}").split(',')]     # α:minutos[:eta], por orden
    minutos = sum(x[1] for x in plan)
    ayuda, total = Ayuda(*(float(x) for x in op['ayuda'].split(':'))) if op.get('ayuda') else None, 0.0
    for alfa, mins, *eta in plan:
        if eta:
            cu.c.red.pr_eta0[z.proy] = eta[0]
        hecho = 0.0
        while hecho < mins * 60.0 - 1e-6:
            lec = LECCIONES[nombre](s.m, s.rng)
            lec.duracion_s = min(trozo, mins * 60.0 - hecho)
            s.episodio(lec, alfa, entrenar=True, premiar=False, ayuda=ayuda if total >= 60.0 * float(op.get('empieza', 1)) - 1e-6 else None)
            hecho += lec.duracion_s
            total += lec.duracion_s
    res = {}
    for modo, alfa in (('llevado', 1.0), ('suelto', 0.0)):
        lec = LECCIONES[nombre](s.m, np.random.default_rng(1000))
        lec.duracion_s = seg
        res[modo] = m.corre(lec, alfa)
        r = res[modo][0]
        print(f"{nombre}, {minutos:g} min; {modo}: acierto {r['acierto']}, {CLAVE[nombre]} {r.get(CLAVE[nombre])}  "
              + ' '.join(f'{k} {v}' for k, v in r.items() if k in lec.medidas and k not in ('segundos', CLAVE[nombre])), flush=True)
    if op.get('traza'):                                        # tic a tic: fase, lo que pide el maestro, lo que quiere el cerebro, los Hz de «cadena»
        np.savez_compressed(op['traza'], claves=np.array(['.'.join(map(str, k)) for k in ids]), **{f'{m_}_{x}': np.array(res[m_][i]) for m_ in res for i, x in ((1, 'fase'), (2, 'maestro'), (3, 'cerebro'), (4, 'hz'))})
    rel = lec.relevantes
    canales = [i for i in range(20) if rel.q.ravel()[i]] + [20 + i for i in range(3) if rel.cabeza[i]] + ([23] if rel.boca else [])
    noms = [f'{SEGMENTOS[i % 10][:7]}.{"id"[i // 10]}' for i in range(20)] + ['giro', 'cabeceo', 'ladeo', 'boca']
    print(' ' * 24 + ''.join(f'{noms[i]:>26}' for i in canales))
    fases = [f for i, f in enumerate(res['llevado'][1]) if f not in res['llevado'][1][:i]]
    for f in fases + ['(todo)']:
        fila = ''
        for i in canales:
            v = []
            for k, (modo, col) in enumerate((('llevado', 0), ('llevado', 1), ('suelto', 1))):
                sel = np.array([f == '(todo)' or x == f for x in res[modo][1]], bool)
                y = res[modo][2 + col][sel, i] if sel.any() else np.array([np.nan])
                v.append(np.nanmean(y) if np.isfinite(y).any() else np.nan)
            fila += f'   {v[0]:+.2f} -> {v[1]:+.2f}/{v[2]:+.2f}±{np.nanstd(y) if np.isfinite(y).any() else np.nan:.2f}'
        n = [np.mean([f == '(todo)' or x == f for x in res[k][1]]) for k in ('llevado', 'suelto')]
        print(f'{f[:14]:<14}{n[0]:4.0%}{n[1]:5.0%} ' + fila)
    g, q = res['llevado'][2], res['llevado'][3]
    fila = ''
    for i in canales:
        ok = np.isfinite(g[:, i])
        r = np.corrcoef(g[ok, i], q[ok, i])[0, 1] if ok.sum() > 10 and g[ok, i].std() > 1e-6 and q[ok, i].std() > 1e-6 else np.nan
        fila += f'{r:+.2f} ({g[ok, i].std():.2f}, {q[ok, i].std():.2f})'.rjust(26)
    print('correlación (desviac.)  ' + fila)
    if ids:
        claves = list(ids)
        for seg in op['cadena'].split(','):
            print(f'{seg}, Hz del flexor/extensor en cada eslabón (llevado | suelto):')
            for f in fases + ['(todo)']:
                fila = f'   {f[:12]:<12}'
                for nombre, *_ in CADENA:
                    if (nombre, seg, 0) in ids:
                        v = []
                        for modo in ('llevado', 'suelto'):
                            sel = np.array([f == '(todo)' or x == f for x in res[modo][1]], bool)
                            v.append('/'.join(f'{res[modo][4][sel, claves.index((nombre, seg, t))].mean():.1f}' if sel.any() else '-' for t in (0, 1)))
                        fila += f'  {nombre} {v[0]} | {v[1]}'
                print(fila)
    mz = z.mira()                                             # ¿se han movido los pesos de los músculos que tocaba?
    k = {n: i for i, n in enumerate(z.nombres)}
    print('fibras paralelas de cada microzona, flexor/extensor (0,5 al nacer; menos: el músculo tira más):')
    print('   ' + '  '.join(f"{SEGMENTOS[i % 10]}.{'id'[i // 10]} " + '/'.join(f"{mz['peso'][k[n]]:.2f}" for n in nombres_zona(z, i)) for i in canales if i < 20))


if __name__ == '__main__':
    main(dict(a.split('=', 1) for a in sys.argv[1:]))
