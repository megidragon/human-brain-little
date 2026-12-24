# -*- coding: utf-8 -*-
"""P148. ¿Cuánto de la orden es ruido, y dónde nace?

La misma escena dos veces, con el maestro llevando el cuerpo: el cerebro siente lo mismo las dos, así que lo que cambia de una a otra es ruido.
Se sigue por el camino de la orden, desde las fibras paralelas hasta la fuerza que se pide.  El cerebro no aprende mientras se mide.

Por grupo de neuronas, en ventanas de `alisa` segundos:

  hz       espigas por segundo de cada neurona
  ruido    lo que cambia de una vez a otra (desviación típica), en partes de la media
  juntas   ese ruido, en veces el que tendrían si cada neurona fuera por su cuenta: más de 1, suben y bajan a la vez

«Fibras» son las paralelas que llegan a las Purkinje de ese músculo, cada espiga por el peso de sus sinapsis: su Hz es el de las granulosas que más le
pesan, y «juntas», cuánto más varía esa suma que si cada granulosa fuera por su cuenta.

De la orden a cada músculo, en partes de la fuerza máxima: la media, y su ruido en ventanas de 0,02 a 2 s.  Y qué parte del ruido de un sitio se
explica con el de los que le mandan, hasta 120 ms antes, ajustando con media escena y acertando la otra media.

    CEREBRO_GUIA=... python p148_ruido.py CEREBRO [CEREBRO…] leccion=boca [dif='{"camino": 0.4}'] [seg=30] [semilla=101] [lado=D] [alisa=0.2]
                                         [musculos=hombro,codo,muneca] [nombres='antes;después'] [salida=NOMBRE] [guarda=PREFIJO]

`guarda` deja lo grabado en PREFIJO_NOMBRE.npz, para repetir las cuentas sin cerebro."""
import json
import os
import sys

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, RAIZ)
sys.path.insert(0, AQUI)
PASO = 0.02
TIPOS = ('flexor', 'extensor')


def camino(r, lado, musculos):
    """Los grupos de neuronas por los que pasa la orden: [(nombre, primera, última)]."""
    otro, sale = 'I' if lado == 'D' else 'D', []
    for etapa, pobs in (('oliva', [f'bul.oliva.{otro}.zonas']), ('Purkinje', [f'cbl.zonas.{lado}.purkinje']),
                        ('nucleo', [f'cbl.zonas.{lado}.nucleo']), ('premotora', [f'med.premotora.{lado}.brazo', f'med.premotora.{lado}.glu']),
                        ('huso', [f'ent.huso.{lado}.cuerpo']), ('motoneurona', [f'sal.medular.{lado}.motoneuronas'])):
        for p in pobs:
            if p in r.idx:
                a = int(r.pop_ini[r.idx[p]])
                sale += [(f'{etapa} {g}', a + int(u), a + int(v)) for g, u, v in r.grupos.get(p) or [] if g.rsplit('_', 1)[0] in musculos]
    for etapa, p in (('M1', f'ctx.m1.{otro}.L5_ET'), ('puente', f'pon.np.{otro}.motor'), ('estrelladas', f'cbl.zonas.{lado}.mli'),
                     ('Golgi VIII', f'cbl.VIII.{lado}.golgi'), ('Golgi ant', f'cbl.ant.{lado}.golgi')):
        a = int(r.pop_ini[r.idx[p]])
        sale.append((etapa, a, a + int(r.pop_n[r.idx[p]])))
    return sale


def paralelas(c, lado, musculos):
    """(números de las granulosas, lo que pesa cada una para las Purkinje de cada músculo)."""
    from cerebro.registro import _ocupadas
    r, destino = c.red, f'cbl.zonas.{lado}.purkinje'
    c.al_dia('syn_tgt', 'syn_cnt', 'syn_w')
    peso = np.zeros((int(r.pop_ini[-1] + r.pop_n[-1]), len(musculos)))
    for q, pr in enumerate(r.proys):
        if pr.regla.startswith('cerebelo') and pr.destino == destino:
            k = _ocupadas(r, q)
            de = int(r.pop_ini[r.pr_src[q]]) + (k - int(r.pr_off[q])) // int(r.pr_K[q])
            for i, m in enumerate(musculos):
                a, b = r.rango(destino, m)
                si = (r.syn_tgt[k] >= a) & (r.syn_tgt[k] < b)
                peso[:, i] += np.bincount(de[si], r.syn_w[k[si]], len(peso))
    cuales = np.nonzero(peso.any(1))[0]
    return cuales, peso[cuales]


def grabar(carpeta, leccion, dificultad, seg, semilla, lado, musculos):
    """Las dos veces, en cada paso: espigas por grupo (2, pasos, grupos), órdenes (2, pasos, músculos), y lo que llega por las fibras paralelas de
    cada flexor y lo que variaría por puro azar (2, 2, pasos, flexores).  Con los nombres y tamaños de los grupos, y el peso y número de las fibras."""
    from cerebro.interfaz import Cuerpo
    from cerebro.interfaz.__main__ import cerebro_adulto
    from entrenamiento.fisica.alumnos import Cerebro
    from entrenamiento.fisica.examen import vivir
    from p127_informacion import Espigas
    c = cerebro_adulto(carpeta=carpeta, dispositivo=os.environ.get('CEREBRO_DISPOSITIVO', 'gpu'), verbose=False)
    cu = Cuerpo(c, dt_ms=20, fisiologia=True, compresion=72.0, deglucion='refleja', detalle='minimo')
    cu.medio.K = 1.0
    alumno, r = Cerebro(cu, correa_callada=True), c.red
    grupos = camino(r, lado, musculos)
    todas = np.unique(np.concatenate([np.arange(a, b) for _, a, b in grupos]))
    espigas, donde = Espigas(c, todas), [np.searchsorted(todas, np.arange(a, b)) for _, a, b in grupos]
    gr = [r.nombres[r.n_pop_din:].index(f'cbl.{x}.{lado}.granulo') for x in ('VIII', 'ant')]
    nombres = [g for g, _, _ in grupos] + ['granulosas VIII', 'granulosas ant']
    n = [b - a for _, a, b in grupos] + [int(r.pop_n[r.n_pop_din + j]) for j in gr]
    cuales, peso = paralelas(c, lado, [f'{q}_flexor' for q in musculos])
    finas, veces = Espigas(c, cuales), []
    with alumno.sin_aprender():
        for _ in range(2):
            alumno.empezar()
            espigas.saca()
            finas.saca()
            cuenta, orden, llega, antes = [], [], [], [r.pop_cuenta[r.n_pop_din:][gr].astype(np.int64)]

            def apunta(m, le, accion, alfa, cuenta=cuenta, orden=orden, llega=llega, antes=antes):
                y = finas.saca().astype(float)
                llega.append([y @ peso, y @ peso ** 2])
                x, ahora = espigas.saca(), r.pop_cuenta[r.n_pop_din:][gr].astype(np.int64)
                cuenta.append([x[d].sum() for d in donde] + list(ahora - antes[0]))
                antes[0] = ahora
                orden.append([accion['articulaciones'][f'{q}_{lado}'][t] for q in musculos for t in TIPOS])
            vivir(leccion, alumno, 1.0, semilla, dificultad, segundos=seg, apuntes=apunta)
            veces.append((np.array(cuenta, float), np.array(orden, float), np.array(llega)))
    fin = min(len(x) for x, _, _ in veces)                     # sin el primer segundo
    cuenta, orden, llega = (np.stack([v[i][50:fin] for v in veces]) for i in range(3))
    return dict(cuenta=cuenta, orden=orden, llega=llega.transpose(0, 2, 1, 3), nombres=nombres, n=n, peso=peso.sum(0), fibras=(peso > 0).sum(0))


def junta(x, k):
    """La media de cada k pasos seguidos."""
    return np.stack([np.convolve(x[:, j], np.ones(k) / k, 'valid') for j in range(x.shape[1])], 1)


def explica(que, con, hasta=6):
    """Qué parte de `que` se acierta en media escena con lo aprendido en la otra media, a partir de `con` hasta `hasta` pasos antes."""
    x, y = np.stack([np.roll(z, d) for z in con for d in range(0, hasta + 1, 2)], 1)[hasta:], que[hasta:]
    x, y, k, sale = (x - x.mean(0)) / x.std(0).clip(1e-9), (y - y.mean()) / max(y.std(), 1e-9), len(y) // 2, []
    for a, b in ((slice(0, k), slice(k, None)), (slice(k, None), slice(0, k))):
        w = np.linalg.solve(x[a].T @ x[a] + 5 * np.eye(x.shape[1]), x[a].T @ y[a])
        sale.append(1 - ((y[b] - x[b] @ w) ** 2).mean() / y[b].var())
    return round(float(np.mean(sale)), 2)


def cuentas(g, musculos, alisa=0.2):
    k, cuenta, orden, nombres, n = max(1, round(alisa / PASO)), g['cuenta'], g['orden'], g['nombres'], g['n']
    s = [junta(x, k) for x in cuenta]
    ruido, media = (s[0] - s[1]) / np.sqrt(2), (s[0].mean(0) + s[1].mean(0)) / 2
    grupos = {x: dict(neuronas=int(n[j]), hz=round(float(media[j] / n[j] / PASO), 2), ruido=round(float(ruido[:, j].std() / media[j]), 3),
                      juntas=round(float(ruido[:, j].std() * k / np.sqrt(media[j] * k)), 1)) for j, x in enumerate(nombres) if media[j] > 0}
    de, pide, viene = {x: ruido[:, j] for j, x in enumerate(nombres)}, {}, {}
    suma, azar = (np.stack([junta(x, k) * k for x in g['llega'][:, i]]) for i in (0, 1))
    for j, q in enumerate(musculos):
        x = de[f'fibras {q}_flexor'] = (suma[0, :, j] - suma[1, :, j]) / np.sqrt(2)
        grupos[f'fibras {q}_flexor'] = dict(
            neuronas=int(g['fibras'][j]), hz=round(float(suma[..., j].mean() / g['peso'][j] / alisa), 2), ruido=round(float(x.std() / suma[..., j].mean()), 3),
            juntas=round(float(x.std() / np.sqrt(azar[..., j].mean())), 1))
    for i, m in enumerate(f'{q}_{t}' for q in musculos for t in TIPOS):
        pide[m] = dict(media=round(float(orden[:, :, i].mean()), 3), ruido={
            str(v): round(float(np.subtract(*(junta(o[:, i:i + 1], max(1, round(v / PASO))) for o in orden)).std() / np.sqrt(2)), 3)
            for v in (0.02, 0.2, 1.0, 2.0)})
        if m.endswith('flexor'):                               # los que cargan con el peso del brazo
            F, O, P, N, Q, M = (f'{e} {m}' for e in ('fibras', 'oliva', 'Purkinje', 'nucleo', 'premotora', 'motoneurona'))
            contraria = O.replace('flexor', 'extensor')        # la del músculo contrario también le llega
            for a, b in ((P, ['granulosas VIII']), (P, [F]), (P, ['estrelladas']), (P, [O, contraria]), (P, [F, 'estrelladas', O, contraria]),
                         (N, [P]), (Q, [N]), (Q, ['M1']), (Q, [N, 'M1']), (M, [Q])):
                if all(x in de for x in [a, *b]):
                    viene[f'{a} <- {" + ".join(b)}'] = explica(de[a], [de[x] for x in b])
    return dict(segundos=round(cuenta.shape[1] * PASO, 1), alisa=alisa, grupos=grupos, orden=pide, explica=viene)


def main():
    cerebros = [a for a in sys.argv[1:] if '=' not in a]
    op = dict(a.split('=', 1) for a in sys.argv[1:] if '=' in a)
    musculos = op.get('musculos', 'hombro,codo,muneca').split(',')
    ruta, todo = os.path.join(AQUI, 'datos', f'p148_{op.get("salida", "ruido")}.json'), {}
    if os.path.exists(ruta):
        with open(ruta, encoding='utf-8') as f:
            todo = json.load(f)
    nombres = op['nombres'].split(';') if 'nombres' in op else [os.path.basename(os.path.normpath(x)) for x in cerebros]
    for carpeta, nombre in zip(cerebros, nombres, strict=True):
        grabado = grabar(os.path.abspath(carpeta), op.get('leccion', 'boca'), json.loads(op.get('dif', '{}')), float(op.get('seg', 30)),
                         int(op.get('semilla', 101)), op.get('lado', 'D'), musculos)
        if 'guarda' in op:
            np.savez_compressed(f'{op["guarda"]}_{nombre}.npz', **grabado)
        r = todo[nombre] = cuentas(grabado, musculos, float(op.get('alisa', 0.2)))
        ensena(nombre, r)
        with open(ruta, 'w', encoding='utf-8') as f:
            json.dump(todo, f, ensure_ascii=False, indent=1)
    print(ruta)


def ensena(nombre, r):
    print(f'{nombre}: {r["segundos"]:.0f} s, ventanas de {r["alisa"]} s')
    for g, x in r['grupos'].items():
        print(f'  {g:<30} {x["neuronas"]:>6} neuronas  {x["hz"]:6.2f} Hz   ruido {x["ruido"]:6.3f}   juntas {x["juntas"]:5.1f}')
    for g, x in r['orden'].items():
        print(f'  orden {g:<24} {x["media"]:.3f} ± ' + '  '.join(f'{y:.3f} ({v} s)' for v, y in x['ruido'].items()))
    for g, x in r['explica'].items():
        print(f'  {g:<74} {x:.2f}')


if __name__ == '__main__':
    main()
