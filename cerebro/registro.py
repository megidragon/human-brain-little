# -*- coding: utf-8 -*-
"""
Registro del aprendizaje: cómo cambian los pesos de un cerebro a lo largo del tiempo.

La media de una vía (Cerebro.pesos) dice poco: puede no moverse mientras la mitad de sus sinapsis sube y la otra mitad baja, que es
lo que hace el cerebelo al aprender un movimiento.  Por eso se sigue siempre la misma muestra de sinapsis de cada vía plástica, desde
que nace el registro, y de cada mirada se apunta:

    peso        media de la vía entera, en proporción a su tope (0-1);
    cambio      cuánto se ha apartado cada sinapsis de su peso de partida (raíz de la media de los cuadrados, 0-1);
    paso        lo mismo desde la mirada anterior: si es casi 0, la vía ya no cambia;
    parecido    correlación entre el cambio de ahora y el de la mirada anterior: 1, el mismo aprendizaje, asentado; 0, olvidado o de paso;
    renovadas   parte de las sinapsis de la muestra que ya no existen (podadas, y su sitio ocupado por otra).

De las microzonas del cerebelo (las que aprenden cada músculo) se apunta además, por músculo y lado, cuántas fibras están en un tope.

Son dos ficheros: la muestra (.npz) y las miradas (.jsonl, una por línea, unos 60 KB cada una; la primera línea lleva los nombres de
las vías).  `leer` las devuelve con los nombres puestos.

    reg = RegistroPesos(c, 'carpeta/pesos')        # crea o continúa carpeta/pesos.npz y carpeta/pesos.jsonl
    reg.mirar(etapa='tras 2 min de comer', minutos=2.0)

    python -m cerebro.registro carpeta/pesos       # resumen: las vías y los músculos que más han cambiado, mirada a mirada
"""
import json
import os
import sys

import numpy as np

POR_VIA = 400                # sinapsis que se siguen de cada vía
POR_ZONA = 4000              # y de cada microzona del cerebelo
COLUMNAS = ('peso', 'cambio', 'paso', 'parecido', 'renovadas')


def _ocupadas(r, q):
    """Posición en syn_* de las sinapsis que existen de la proyección q."""
    n, K = int(r.pop_n[r.pr_src[q]]), int(r.pr_K[q])
    if n == 0 or K == 0:
        return np.zeros(0, np.int64)
    cnt = r.syn_cnt[int(r.pr_coff[q]):int(r.pr_coff[q]) + n].astype(np.int64)
    return np.nonzero((np.arange(K)[None, :] < cnt[:, None]).ravel())[0] + int(r.pr_off[q])


def _muestra(rng, x, n):
    return x if x.size <= n else np.sort(rng.choice(x, n, replace=False))


class RegistroPesos:
    def __init__(self, c, ruta=None, semilla=20261223):
        """Con `ruta`, continúa el registro que haya ahí si es del mismo cerebro (misma escala y semilla, mismas vías)."""
        self.c, self.ruta = c, ruta
        self.n_miradas = 0
        self.antes = None
        if not (ruta and os.path.exists(ruta + '.npz') and self._continuar()):
            self._empezar(np.random.default_rng(semilla))

    # ------------------------------------------------------------- la muestra
    def _firma(self):
        return self.c.red.firma()

    def _claves(self):
        return [f'{pr.origen}>{pr.destino}' for pr in self.c.red.proys if pr.regla != 'fija']

    def _empezar(self, rng):
        c, r = self.c, self.c.red
        c.al_dia('syn_tgt', 'syn_cnt', 'syn_w')
        vias = [q for q, pr in enumerate(r.proys) if pr.regla != 'fija']
        trozos = [_muestra(rng, _ocupadas(r, q), POR_VIA) for q in vias]
        self.via = np.repeat(np.arange(len(vias), dtype=np.int32), [x.size for x in trozos])
        self.sin = np.concatenate(trozos) if trozos else np.zeros(0, np.int64)
        # las microzonas: por músculo, todas las fibras paralelas que llegan a sus células de Purkinje
        self.zonas, zs, zt, zz = self._zonas(), [], [], []
        if self.zonas:
            de = np.full(r.n_din, -1, np.int64)
            for i, (pob, grupo, _) in enumerate(self.zonas):
                a, b = r.rango(pob, grupo)
                de[a:b] = i
            juntas = [[] for _ in self.zonas]
            for q, pr in enumerate(r.proys):
                if pr.regla.startswith('cerebelo') and ('.zonas.' in pr.destino or '.cabeza.' in pr.destino):
                    k = _ocupadas(r, q)
                    z = de[r.syn_tgt[k]]
                    for i in np.unique(z[z >= 0]):
                        juntas[i].append((k[z == i], float(r.pr_wmax[q])))
            for i, trozos in enumerate(juntas):
                if trozos:
                    k = np.concatenate([x for x, _ in trozos])
                    w = np.concatenate([np.full(x.size, t, np.float32) for x, t in trozos])
                    sel = _muestra(rng, np.arange(k.size), POR_ZONA)
                    zs.append(k[sel]), zt.append(w[sel]), zz.append(np.full(sel.size, i, np.int32))
        self.z_sin = np.concatenate(zs) if zs else np.zeros(0, np.int64)
        self.z_tope = np.concatenate(zt) if zt else np.zeros(0, np.float32)
        self.z_de = np.concatenate(zz) if zz else np.zeros(0, np.int32)
        self.destino, self.w0 = r.syn_tgt[self.sin].copy(), r.syn_w[self.sin] / self._tope()
        self.z_w0 = r.syn_w[self.z_sin] / self.z_tope
        if self.ruta:
            os.makedirs(os.path.dirname(self.ruta) or '.', exist_ok=True)
            if os.path.exists(self.ruta + '.jsonl'):          # de otro cerebro: se aparta, no se borra
                k = 1
                while os.path.exists(f'{self.ruta}_{k}.jsonl'):
                    k += 1
                os.replace(self.ruta + '.jsonl', f'{self.ruta}_{k}.jsonl')
            tmp = self.ruta + '.tmp.npz'
            np.savez_compressed(tmp, firma=self._firma(), via=self.via, sin=self.sin, destino=self.destino, w0=self.w0,
                                z_sin=self.z_sin, z_tope=self.z_tope, z_de=self.z_de, z_w0=self.z_w0)
            os.replace(tmp, self.ruta + '.npz')
            self._cabecera()

    def _cabecera(self):
        self._apuntar(dict(columnas=COLUMNAS, vias=self._claves(), reglas=[pr.regla for pr in self.c.red.proys if pr.regla != 'fija']))

    def _tope(self):
        r = self.c.red
        return np.array([max(float(r.pr_wmax[q]), 1e-9) for q, pr in enumerate(r.proys) if pr.regla != 'fija'], np.float32)[self.via]

    def _apuntar(self, fila):
        with open(self.ruta + '.jsonl', 'a', encoding='utf-8') as f:
            f.write(json.dumps(fila, ensure_ascii=False, separators=(',', ':')) + '\n')

    def _zonas(self):
        """[(población, músculo, nombre)] de las microzonas que tenga este genoma."""
        from .genoma.aprendizaje import CABEZA, ORDEN
        r, out = self.c.red, []
        for pob, musculos in (('cbl.zonas.{}.purkinje', ORDEN), ('cbl.cabeza.{}.purkinje', CABEZA)):
            for h in 'ID':
                if pob.format(h) in r.idx:
                    out += [(pob.format(h), m, f'{m}.{h.lower()}') for m in musculos]
        return out

    def _continuar(self):
        with np.load(self.ruta + '.npz') as f:
            if str(f['firma']) != self._firma():
                return False
            for k in ('via', 'sin', 'destino', 'w0', 'z_sin', 'z_tope', 'z_de', 'z_w0'):
                setattr(self, k, f[k])
        self.zonas = self._zonas()
        if os.path.exists(self.ruta + '.jsonl'):
            with open(self.ruta + '.jsonl', encoding='utf-8') as f:
                self.n_miradas = max(0, sum(1 for _ in f) - 1)
        else:
            self._cabecera()
        return True

    # ------------------------------------------------------------- mirar
    @staticmethod
    def _por(grupo, x, n):
        return np.bincount(grupo, x, minlength=n) / np.maximum(np.bincount(grupo, minlength=n), 1)

    def mirar(self, etapa='', **datos):
        """Apunta cómo están los pesos ahora.  `datos`: lo que se quiera guardar con la mirada (minutos, lo que hace el cuerpo...)."""
        c, r = self.c, self.c.red
        c.al_dia('syn_tgt', 'syn_w', 'syn_cnt')
        suma, cuenta = c._estadistica_pesos()
        vias = [q for q, pr in enumerate(r.proys) if pr.regla != 'fija']
        n, por = len(vias), lambda x: self._por(self.via, x, n)
        w = r.syn_w[self.sin] / self._tope()
        sigue = r.syn_tgt[self.sin] == self.destino            # la misma sinapsis: un hueco podado puede tener ya otra
        d = np.where(sigue, w - self.w0, 0.0)
        viva = np.maximum(por(sigue.astype(float)), 1e-9)
        v = dict(peso=suma[vias] / np.maximum(cuenta[vias], 1) / np.maximum(r.pr_wmax[vias], 1e-9), cambio=np.sqrt(por(d ** 2) / viva),
                 renovadas=np.where(np.bincount(self.via, minlength=n) > 0, 1.0 - viva, 0.0))
        zd = r.syn_w[self.z_sin] / self.z_tope - self.z_w0
        nz, porz, antes = len(self.zonas), lambda x: self._por(self.z_de, x, len(self.zonas)), self.antes
        if antes is not None:
            v['paso'] = np.sqrt(por((d - antes[0]) ** 2) / viva)
            v['parecido'] = por(d * antes[0]) / np.maximum(np.sqrt(por(d ** 2) * por(antes[0] ** 2)), 1e-12)
        fila = dict(etapa=etapa, cerebro_s=round(c.t / 1000.0, 1), **datos)
        fila['v'] = {k: np.round(v[k], 4).tolist() for k in COLUMNAS if k in v}
        if nz:
            zw = zd + self.z_w0
            z = dict(peso=porz(zw), cambio=np.sqrt(porz(zd ** 2)), en_cero=porz((zw < 0.03).astype(float)), en_tope=porz((zw > 0.97).astype(float)))
            if antes is not None:
                z['paso'] = np.sqrt(porz((zd - antes[1]) ** 2))
                z['parecido'] = porz(zd * antes[1]) / np.maximum(np.sqrt(porz(zd ** 2) * porz(antes[1] ** 2)), 1e-12)
            fila['musculos'] = {nombre: {k: round(float(x[i]), 4) for k, x in z.items()} for i, (_, _, nombre) in enumerate(self.zonas)}
        self.antes = (d, zd)
        self.n_miradas += 1
        if self.ruta:
            self._apuntar(fila)
        return con_nombres(fila, self._claves(), [pr.regla for pr in r.proys if pr.regla != 'fija'])


def con_nombres(fila, claves, reglas):
    """La mirada con `vias` = {vía: {columna: valor}} y su regla.  De las proyecciones con el mismo origen y destino (por tramos o por
    retardos), la que más cambia."""
    v, out = fila['v'], {}
    for i, k in enumerate(claves):
        if k not in out or v['cambio'][i] > out[k]['cambio']:
            out[k] = dict({col: v[col][i] for col in v}, regla=reglas[i])
    return dict({k: x for k, x in fila.items() if k != 'v'}, vias=out)


def que_aprenden(mirada, aprenden=True):
    """Las vías de una mirada que aprenden (STDP, dopamina, cerebelo) o, con False, las inhibidoras: esas solo reajustan el freno de cada
    neurona a su actividad, y cambian mucho sin que haya nada aprendido."""
    return [k for k, x in mirada['vias'].items() if (x['regla'] != 'inh') == aprenden]


def leer(ruta):
    """Las miradas de un registro, en orden, con el nombre de cada vía."""
    ruta = ruta if ruta.endswith('.jsonl') else ruta + '.jsonl'
    filas, claves, reglas = [], [], []
    with open(ruta, encoding='utf-8') as f:
        for x in f:
            x = json.loads(x)
            if 'columnas' in x:
                claves, reglas = x['vias'], x['reglas']
            else:
                filas.append(con_nombres(x, claves, reglas))
    return filas


def resumen(filas, n=20):
    """Las vías y los músculos que más han cambiado, en texto."""
    out = [f'{len(filas)} miradas, de {filas[0]["cerebro_s"] / 60:.1f} a {filas[-1]["cerebro_s"] / 60:.1f} min de vida del cerebro']
    ult = filas[-1]
    for aprenden, titulo in ((True, 'Vías que aprenden'), (False, 'Vías inhibidoras (reajuste del freno)')):
        orden = sorted(que_aprenden(ult, aprenden), key=lambda k: -ult['vias'][k]['cambio'])
        out.append(f'\n{titulo}, las que más se han apartado de su peso de partida (de {len(orden)}): cambio en cada mirada, 0-1')
        for k in orden[:n if aprenden else n // 3]:
            out.append(f'  {k[:64]:<64} peso {filas[0]["vias"].get(k, {}).get("peso", float("nan")):.3f} -> {ult["vias"][k]["peso"]:.3f}  '
                       + ' '.join(f'{f["vias"].get(k, {}).get("cambio", float("nan")):.3f}' for f in filas[-12:]))
    if 'musculos' in ult:
        out.append('\nMúsculos (fibras paralelas de su microzona): peso medio en cada mirada; por debajo de 0,5 el músculo tira más')
        for k in sorted(ult['musculos'], key=lambda k: -ult['musculos'][k]['cambio'])[:n]:
            x = ult['musculos'][k]
            out.append(f'  {k:<16} cambio {x["cambio"]:.3f}  en los topes {x["en_cero"]:.2f}/{x["en_tope"]:.2f}  '
                       + ' '.join(f'{f["musculos"][k]["peso"]:.2f}' for f in filas[-12:]))
    return '\n'.join(out)


if __name__ == '__main__':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass
    print(resumen(leer(sys.argv[1]), int(sys.argv[2]) if len(sys.argv) > 2 else 20))
