# -*- coding: utf-8 -*-
"""
p38: por qué la imitación no enseña.  Dos medidas, las dos con el mundo, el maestro y la sesión del entrenamiento
(`entrenamiento/`), sin tocarlos.

    python p38_imitacion.py grabar SALIDA [lecciones=mirar,comer,...] [episodios=3] [alumno=NOMBRE] [alfa=1]
        Vive episodios de entrenamiento y guarda, tic a tic: lo que pide el maestro, la intención del cerebro y su
        costumbre en cada canal, la ganancia, el premio, la dopamina, y las espigas de la salida de M1 por mapa y
        segmento, de las premotoras, de las motoneuronas por músculo y de las demás vías que bajan a la médula.

    python p38_imitacion.py autoridad SALIDA
        Cuánto mueve la corteza motora cada canal.  Con el aprendizaje parado y el cuerpo suelto (α = 0), pone la
        consigna de las neuronas de salida de M1 de un segmento en su tope (4 las de un mapa, 0,25 las del otro)
        y mide cuánto cambia la intención.  Es lo más que podría conseguir la regla si acertara del todo.

Sin `alumno` parte de la plantilla del genoma adoptado.  ESCALA y DISPOSITIVO, por el entorno (0.1 y gpu).
"""
import json
import os
import sys
import time

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, RAIZ)
DATOS = os.path.join(AQUI, 'datos')
ESCALA = float(os.environ.get('ESCALA', '0.1'))
DISPOSITIVO = os.environ.get('DISPOSITIVO', 'gpu')
ANCHO = 0.035                                   # de la salida de M1 que toca a cada segmento en cada mapa


def grupos(r):
    """Las neuronas que se cuentan, por grupo.  La salida de M1 se parte como la parte el genoma: el mapa de los
    flexores (0-0,35), el de los extensores (0,35-0,7), cada uno con sus 10 segmentos, y la cara (0,7-1)."""
    from cerebro.genoma.aprendizaje import ORDEN
    from cerebro.genoma.salidas import MUSCULOS, SEGMENTOS
    g = {}
    for h in 'ID':
        a, b = r.rango(f'ctx.m1.{h}.L5_ET')
        u = (np.arange(b - a) + 0.5) / (b - a)
        for k in range(20):
            sel = (u >= k * ANCHO) & (u < (k + 1) * ANCHO)
            g[f"et_{'flex' if k < 10 else 'ext'}_{SEGMENTOS[k % 10]}_{h}"] = a + np.nonzero(sel)[0]
        g[f'et_cara_{h}'] = a + np.nonzero(u >= 0.7)[0]
        for m in ORDEN:
            g[f'pm_{m}_{h}'] = np.arange(*r.rango(f'med.premotora.{h}.glu', m))
        for m in MUSCULOS:
            g[f'moto_{m}_{h}'] = np.arange(*r.rango(f'sal.medular.{h}.motoneuronas', m))
        for clave, pob in (('xi', 'sal.cuello.{h}.XI'), ('v', 'sal.masticacion.{h}.V'), ('pmc', 'ctx.premotor.{h}.L5_ET'),
                           ('sma', 'ctx.sma.{h}.L5_ET'), ('rojo', 'mes.rojo.{h}.magno'), ('frp', 'pon.frp.{h}.glu'),
                           ('frb', 'bul.frb.{h}.glu'), ('cs', 'mes.cs.{h}.profundo'), ('asta', 'med.asta.{h}.flexora'),
                           ('vest', 'pon.vestibular.{h}.glu'), ('oliva', 'bul.oliva.{h}.IO'),
                           ('interp', 'cbl.interpuesto.{h}.glu'), ('dentado', 'cbl.dentado.{h}.glu'),
                           ('fastigio', 'cbl.fastigio.{h}.glu'), ('rojop', 'mes.rojo.{h}.parvo'), ('vl', 'tal.vl.{h}.TC'),
                           ('propio', 'ent.propio.{h}.cuerpo'), ('m1it', 'ctx.m1.{h}.L5_IT'), ('d1', 'gb.putamen.{h}.dMSN'),
                           ('ia', 'med.ia.{h}.GABA')):
            try:
                g[f'{clave}_{h}'] = np.arange(*r.rango(pob.format(h=h)))
            except Exception:
                pass
        for clave, pob, lista in (('ib', 'ent.tendon.{h}.cuerpo', MUSCULOS), ('oz', 'bul.oliva.{h}.zonas', ORDEN),
                                  ('pz', 'cbl.zonas.{h}.purkinje', ORDEN), ('nz', 'cbl.zonas.{h}.nucleo', ORDEN),
                                  ('rz', 'mes.rojo.{h}.zonas', ORDEN)):
            if pob.format(h=h) in r.nombres:
                for m in lista:
                    g[f'{clave}_{m}_{h}'] = np.arange(*r.rango(pob.format(h=h), m))
        pk = [np.arange(*r.rango(n)) for n in r.nombres if n.startswith('cbl.') and n.endswith(f'.{h}.purkinje') and '.zonas.' not in n]
        if pk:
            g[f'purkinje_{h}'] = np.concatenate(pk)
    return {k: v for k, v in g.items() if v.size}


class Grabadora:
    """Se engancha a la sesión y apunta una fila por tic."""

    def __init__(self, sesion, G):
        self.s, self.c = sesion, sesion.cu.c
        self.claves = list(G)
        self.todo = np.concatenate([G[k] for k in self.claves])
        self.cortes = np.concatenate([[0], np.cumsum([G[k].size for k in self.claves])[:-1]])
        self.tam = np.array([G[k].size for k in self.claves])
        self.c.vigilar(self.todo)
        self.filas, self.cuentas = [], []
        self.estado = dict(gan=None, premio=False)
        self.cond = 0
        orig = sesion.premio.paso

        def paso(gan):
            dado = orig(gan)
            self.estado = dict(gan=gan, premio=dado)
            return dado
        sesion.premio.paso = paso
        orig_paso = sesion.cu.paso

        def paso_cuerpo(obs):
            accion = orig_paso(obs)
            self.accion = accion
            return accion
        sesion.cu.paso = paso_cuerpo
        self.accion = None

    def enganchar(self, leccion, li, ep):
        orig = leccion.tic

        def tic(accion, andado):
            orig(accion, andado)
            s = self.s
            cq, cc, cm = s.costumbre
            gan = self.estado['gan']
            an = (self.accion or {}).get('animo') or {}
            self.filas.append(np.concatenate([
                [li, ep, self.cond, np.nan if gan is None else gan, float(self.estado['premio']),
                 an.get('DA_accumbens', np.nan), an.get('dopamina', np.nan)],
                s.qc.ravel(), s._g_q.ravel(), cq.ravel(), s.cab_c, s._g_cab, cc, [s.mand, s._g_boca, cm]]))
            self.cuentas.append(np.add.reduceat(self.c.cuentas(self.todo).astype(np.int64), self.cortes))
            self.estado = dict(gan=None, premio=False)
        leccion.tic = tic

    def guardar(self, salida, **meta):
        os.makedirs(DATOS, exist_ok=True)
        np.savez_compressed(os.path.join(DATOS, salida + '.npz'), filas=np.array(self.filas, np.float32),
                            cuentas=np.array(self.cuentas, np.int64), claves=np.array(self.claves), tam=self.tam,
                            meta=json.dumps(meta, ensure_ascii=False))


def preparar(alumno):
    from entrenamiento.__main__ import cargar
    from entrenamiento.mundo import Mundo
    from entrenamiento.sesion import Sesion
    plantilla = os.environ.get('PLANTILLA', '')            # un cerebro de ensayo (p40_desarrollar.py)
    if plantilla and not alumno:
        from cerebro.interfaz.__main__ import cerebro_adulto
        from entrenamiento.__main__ import _cuerpo
        cu = _cuerpo(cerebro_adulto(carpeta=plantilla, dispositivo=DISPOSITIVO))
    else:
        cu, _, _ = cargar(alumno or None, not alumno, ESCALA, 1, DISPOSITIVO, None)
    cu.c.q.plast = 2.0
    s = Sesion(cu, Mundo(1), np.random.default_rng(38), premio='dulce')
    return cu, s


def grabar(salida, op):
    from entrenamiento.lecciones import LECCIONES
    cu, s = preparar(op.get('alumno', ''))
    gr = Grabadora(s, grupos(cu.c.red))
    nombres = op.get('lecciones', 'mirar,comer,andar,ir_a_comida,buscar,volver_a_casa,descansar,dormir').split(',')
    alfa, n = float(op.get('alfa', 1.0)), int(op.get('episodios', 3))
    entrenar = op.get('entrenar', '1') == '1'
    res = []
    for li, nombre in enumerate(nombres):
        for ep in range(n):
            lec = LECCIONES[nombre](s.m, np.random.default_rng(1000 + ep) if not entrenar else s.rng)
            gr.enganchar(lec, li, ep)
            t0 = time.time()
            x = s.episodio(lec, alfa if entrenar else 0.0, entrenar=entrenar)
            res.append(x)
            print(f"{nombre:<14} ep {ep}  parte {x['parte']}  acierto {x['acierto']}  premios {x['premios']}  ({time.time() - t0:.0f} s)",
                  flush=True)
    gr.guardar(salida, lecciones=nombres, resultados=res, modo='grabar', alfa=alfa, entrenar=entrenar,
               alumno=op.get('alumno', ''))


def autoridad(salida, op):
    """Consigna en el tope para las neuronas de un segmento, y lo que cambia la intención."""
    from entrenamiento.lecciones import LECCIONES
    cu, s = preparar(op.get('alumno', ''))
    c, r = cu.c, cu.c.red
    G = grupos(r)
    gr = Grabadora(s, G)
    espera, medida = int(op.get('espera', 3)), int(op.get('medida', 2))
    BRAZO = ('hombro', 'codo', 'muneca', 'dedos_mano')
    PIERNA = ('cadera', 'rodilla', 'tobillo')
    # (lección, nombre, {grupo de la salida de M1: consigna})
    planes = [
        ('comer', 'sin tocar', {}),
        ('comer', 'brazo D: flexores 4, extensores 0,25', {**{f'et_flex_{x}_I': 4.0 for x in BRAZO}, **{f'et_ext_{x}_I': 0.25 for x in BRAZO}}),
        ('comer', 'brazo D: flexores 0,25, extensores 4', {**{f'et_flex_{x}_I': 0.25 for x in BRAZO}, **{f'et_ext_{x}_I': 4.0 for x in BRAZO}}),
        ('descansar', 'sin tocar', {}),
        ('descansar', 'piernas: flexores 4, extensores 0,25', {**{f'et_flex_{x}_{h}': 4.0 for x in PIERNA for h in 'ID'}, **{f'et_ext_{x}_{h}': 0.25 for x in PIERNA for h in 'ID'}}),
        ('descansar', 'piernas: flexores 0,25, extensores 4', {**{f'et_flex_{x}_{h}': 0.25 for x in PIERNA for h in 'ID'}, **{f'et_ext_{x}_{h}': 4.0 for x in PIERNA for h in 'ID'}}),
        ('mirar', 'sin tocar', {}),
        ('mirar', 'cuello: M1 izquierda 4, derecha 0,25', {'et_ext_dedos_pie_I': 4.0, 'et_ext_tobillo_I': 4.0, 'et_ext_dedos_pie_D': 0.25, 'et_ext_tobillo_D': 0.25}),
        ('mirar', 'cuello: M1 izquierda 0,25, derecha 4', {'et_ext_dedos_pie_I': 0.25, 'et_ext_tobillo_I': 0.25, 'et_ext_dedos_pie_D': 4.0, 'et_ext_tobillo_D': 4.0}),
    ]
    solo = op.get('lecciones')
    res = []
    for cond, (nombre, etiqueta, patron) in enumerate(planes):
        if solo and nombre not in solo.split(','):
            continue
        cons = c.consigna
        a, b = r.rango('ctx.m1.I.L5_ET')[0], r.rango('ctx.m1.D.L5_ET')[1]
        cons[min(a, r.rango('ctx.m1.D.L5_ET')[0]):max(b, r.rango('ctx.m1.I.L5_ET')[1])] = 1.0
        for k, v in patron.items():
            cons[G[k]] = v
        c.gpu.subir_consigna(cons) if c.gpu is not None else None
        gr.cond = cond
        t0 = time.time()
        for ep in range((espera if patron else 0) + medida):
            lec = LECCIONES[nombre](s.m, np.random.default_rng(1000 + ep % 2))
            mide = ep >= (espera if patron else 0)
            if mide:
                gr.enganchar(lec, cond, ep)
            x = s.episodio(lec, 0.0, entrenar=False)
            if mide:
                res.append(dict(x, cond=cond, etiqueta=etiqueta))
        cons2 = c.consigna
        ok = all(abs(float(cons2[G[k]].mean()) - v) < 0.05 * v for k, v in patron.items())
        print(f"{nombre:<10} {etiqueta:<42} parte {np.mean([x['parte'] for x in res if x['cond'] == cond]):+.4f}"
              f"  consigna puesta: {'sí' if ok else 'NO'}  ({time.time() - t0:.0f} s)", flush=True)
    gr.guardar(salida, planes=[(a, b, c_) for a, b, c_ in planes], resultados=res, modo='autoridad')


def ensayo(salida, op):
    """Una lección con el premio puesto solo en unos canales, entrenada unos minutos, con evaluación antes y después.
    Dice si, quitando el reparto del premio entre muchos canales, la regla aprende la postura que pide el maestro."""
    from entrenamiento.lecciones import LECCIONES, Relevantes
    from entrenamiento.cinematica import LADOS
    from cerebro.genoma.salidas import SEGMENTOS
    from entrenamiento.mundo import Mundo
    from entrenamiento.sesion import Sesion
    cu, s = preparar(op.get('alumno', ''))
    modo = op.get('premio', 'dulce')
    s = Sesion(cu, Mundo(1), np.random.default_rng(int(op.get('azar', 38))), premio=modo)
    c, r = cu.c, cu.c.red
    G = grupos(r)
    gr = Grabadora(s, G)
    nombre = op.get('leccion', 'comer')
    art, cab, boca = [], [], False
    for x in op.get('canales', 'hombro_D,codo_D,muneca_D,dedos_mano_D').split(','):
        if x == 'mandibula':
            boca = True
        elif x.startswith('cabeza_'):
            cab.append(('giro', 'cabeceo', 'ladeo').index(x[7:]))
        else:
            seg, lado = x.rsplit('_', 1)
            art.append((LADOS.index(lado), SEGMENTOS.index(seg)))
    rel = Relevantes(articulaciones=art, cabeza=cab, boca=boca)
    minutos, alfa = float(op.get('minutos', 20)), float(op.get('alfa', 1.0))
    res = []

    def consignas():
        cons = c.consigna
        return {k: float(np.exp(np.log(cons[v]).mean())) for k, v in G.items() if k.startswith('et_')}

    def evalua(fase, cond):
        gr.cond = cond
        for ep in range(int(op.get('evaluaciones', 2))):
            lec = LECCIONES[nombre](s.m, np.random.default_rng(1000 + ep))
            lec.relevantes = rel
            gr.enganchar(lec, cond, ep)
            x = s.episodio(lec, 0.0, entrenar=False)
            res.append(dict(x, fase=fase))
            print(f"{fase:<8} acierto {x['acierto']:.4f}  parte {x['parte']:+.4f}", flush=True)

    c0 = consignas()
    evalua('antes', 0)
    gr.cond = 1
    hecho, k, t0 = 0.0, 0, time.time()
    while hecho < minutos * 60.0:
        lec = LECCIONES[nombre](s.m, s.rng)
        lec.relevantes = rel
        gr.enganchar(lec, 1, k)
        x = s.episodio(lec, alfa, entrenar=True)
        res.append(dict(x, fase='entrena'))
        hecho += x['segundos']
        k += 1
        if k % 4 == 0:
            cc = consignas()
            txt = '  '.join(f"{seg}: flex {cc[f'et_flex_{seg}_{h}']:.2f} ext {cc[f'et_ext_{seg}_{h}']:.2f}"
                            for (l, sg) in art[:4] for seg, h in [(SEGMENTOS[sg], 'D' if LADOS[l] == 'I' else 'I')])
            print(f"min {hecho / 60:4.0f}  acierto {x['acierto']:.4f}  premios {x['premios']:>2}  consigna M1 · {txt}  ({time.time() - t0:.0f} s)",
                  flush=True)
    evalua('después', 2)
    gr.guardar(salida, modo='ensayo', leccion=nombre, canales=op.get('canales', ''), premio=modo, resultados=res,
               consigna_antes=c0, consigna_despues=consignas(), lecciones=[nombre, nombre, nombre])


if __name__ == '__main__':
    modo, salida = sys.argv[1], sys.argv[2]
    op = dict(a.split('=', 1) for a in sys.argv[3:])
    {'grabar': grabar, 'autoridad': autoridad, 'ensayo': ensayo}[modo](salida, op)
