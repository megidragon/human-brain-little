# -*- coding: utf-8 -*-
"""
p38: análisis de las grabaciones de `p38_imitacion.py`.

    python p38_analizar.py seguir GRABACION        cuánto sigue la intención del cerebro al maestro, canal a canal
    python p38_analizar.py premio GRABACION        qué precede al premio: la corteza, la médula o el maestro
    python p38_analizar.py autoridad GRABACION     cuánto cambia la intención con la consigna de M1 en el tope

Columnas de una fila (un tic de 50 ms): lección, episodio, condición, ganancia, premio, dopamina del accumbens,
dopamina (ATV), intención (20), maestro (20), costumbre (20), cabeza: intención, maestro y costumbre (3 + 3 + 3),
mandíbula: intención, maestro y costumbre.
"""
import json
import os
import sys

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, RAIZ)
DATOS = os.path.join(AQUI, 'datos')
SEG = ['dedos_pie', 'tobillo', 'rodilla', 'cadera', 'tronco', 'cuello', 'hombro', 'codo', 'muneca', 'dedos_mano']
CANALES = [f'{s}_{l}' for l in 'ID' for s in SEG] + ['cabeza_giro', 'cabeza_cabeceo', 'cabeza_ladeo', 'mandibula']
DT = 0.05


def cargar(nombre):
    z = np.load(os.path.join(DATOS, nombre + '.npz'), allow_pickle=False)
    f = z['filas'].astype(np.float64)
    meta = json.loads(str(z['meta']))
    d = dict(lec=f[:, 0].astype(int), ep=f[:, 1].astype(int), cond=f[:, 2].astype(int), gan=f[:, 3], premio=f[:, 4] > 0,
             da=f[:, 5], vta=f[:, 6])
    # intención, maestro y costumbre de los 24 canales, en las unidades de la sesión (el error es |a - b| / 2,
    # salvo la mandíbula, que es |a - b|)
    d['qc'] = np.concatenate([f[:, 7:27], f[:, 67:70], f[:, 76:77]], 1)
    d['g'] = np.concatenate([f[:, 27:47], f[:, 70:73], f[:, 77:78]], 1)
    d['cq'] = np.concatenate([f[:, 47:67], f[:, 73:76], f[:, 78:79]], 1)
    claves = [str(x) for x in z['claves']]
    cu = z['cuentas'].astype(np.float64)
    d['hz'] = np.vstack([np.zeros((1, cu.shape[1])), np.diff(cu, axis=0)]) / (z['tam'][None, :] * DT)
    d['hz'][d['hz'] < 0] = 0.0
    d['claves'] = claves
    return d, meta


def relevantes(nombre):
    from entrenamiento.lecciones import LECCIONES
    rel = LECCIONES[nombre].relevantes
    return np.concatenate([rel.q.ravel(), rel.cabeza, [rel.boca]])


def escala():
    e = np.full(24, 2.0)
    e[23] = 1.0
    return e


def seguir(nombre):
    """Por lección: lo que el maestro se aparta de la costumbre del cerebro, lo que se mueve la intención del cerebro
    por su cuenta, y cuánto de lo uno sigue a lo otro (la pendiente de intención - costumbre sobre maestro - costumbre)."""
    d, meta = cargar(nombre)
    E = escala()
    print(f"{nombre}: {meta.get('alumno') or 'plantilla'}, α = {meta.get('alfa')}, {len(d['lec'])} tics")
    print(f"{'lección':<14}{'canales':>8}{'pide':>8}{'se mueve':>10}{'sigue':>8}{'parte':>8}{'tope fijo':>10}   los canales que más pide el maestro (pide / se mueve / sigue)")
    out = {}
    for li, lec in enumerate(meta['lecciones']):
        m = d['lec'] == li
        rel = relevantes(lec)
        g, qc, cq = d['g'][m], d['qc'][m], d['cq'][m]
        pide_t, mueve_t, num, den, eh_t, ganado, fijo = 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0
        filas = []
        for ch in np.nonzero(rel)[0]:
            ok = ~np.isnan(g[:, ch])
            if ok.sum() < 20:
                continue
            x = (g[ok, ch] - cq[ok, ch]) / E[ch]            # lo que pide el maestro, respecto a la costumbre
            y = (qc[ok, ch] - cq[ok, ch]) / E[ch]           # lo que hace la intención, respecto a la costumbre
            eh, ec = np.abs(x), np.abs(x - y)
            pide_t += eh.sum(); mueve_t += np.abs(y).sum(); num += (x * y).sum(); den += (x * x).sum()
            eh_t += eh.sum(); ganado += (eh - ec).sum()
            # lo más que daría un cambio fijo de postura: la costumbre se iría con él, así que no cuenta nada
            dfijo = np.median(g[ok, ch] - qc[ok, ch]) / E[ch]
            fijo += (np.abs(x) - np.abs(x - y)).sum() * 0.0 + 0.0 * dfijo
            filas.append((eh.mean(), CANALES[ch], np.abs(y).mean(), (x * y).sum() / max(1e-12, (x * x).sum()), ok.mean()))
        filas.sort(reverse=True)
        n = max(1, int(rel.sum()))
        txt = '  '.join(f'{c} {a:.3f}/{b:.3f}/{s:+.2f}' for a, c, b, s, _ in filas[:4])
        tics = max(1, m.sum())
        print(f"{lec:<14}{int(rel.sum()):>8}{pide_t / tics / n:>8.4f}{mueve_t / tics / n:>10.4f}{num / max(1e-12, den):>+8.3f}"
              f"{ganado / max(1e-12, eh_t):>+8.3f}{0.0:>10.1f}   {txt}")
        out[lec] = dict(pide=pide_t / tics / n, mueve=mueve_t / tics / n, sigue=num / max(1e-12, den), parte=ganado / max(1e-12, eh_t),
                        canales=[dict(canal=c, pide=a, mueve=b, sigue=s, guiado=gg) for a, c, b, s, gg in filas])
    with open(os.path.join(DATOS, nombre + '_seguir.json'), 'w', encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    return out


def _disparado(x, tics, antes, despues):
    """Media de x alrededor de los tics dados."""
    n = len(x)
    ok = tics[(tics >= antes) & (tics < n - despues)]
    if not ok.size:
        return None
    return np.mean([x[t - antes:t + despues] for t in ok], axis=0)


def premio(nombre):
    """Qué sube antes de un premio.  Para cada grupo de neuronas: su tasa en los 0,5 s de antes del premio menos su
    tasa media, en desviaciones de lo que sale con los premios puestos en otros momentos de la misma lección."""
    d, meta = cargar(nombre)
    rng = np.random.default_rng(0)
    claves = d['claves']
    fam = {}
    for k, c in enumerate(claves):
        f = c.split('_')[0]
        if f == 'et':
            f = 'M1 ' + c.split('_')[1]
        fam.setdefault(f, []).append(k)
    NOM = {'M1 flex': 'salida de M1, mapa flexor', 'M1 ext': 'salida de M1, mapa extensor', 'M1 cara': 'salida de M1, cara',
           'pm': 'premotoras de la médula', 'moto': 'motoneuronas', 'xi': 'cuello (XI)', 'v': 'masticación (V)',
           'pmc': 'corteza premotora (L5)', 'sma': 'área motora suplementaria (L5)', 'rojo': 'núcleo rojo',
           'frp': 'reticular pontina', 'frb': 'reticular bulbar', 'cs': 'colículo superior', 'asta': 'asta: retirada',
           'vest': 'núcleos vestibulares'}
    print(f"{nombre}: qué precede al premio (z frente a premios barajados; |z| > 3 es señal)")
    out = {}
    for li, lec in enumerate(meta['lecciones']):
        m = np.nonzero(d['lec'] == li)[0]
        pr = np.nonzero(d['premio'][m])[0]
        if pr.size < 10:
            continue
        hz = d['hz'][m]
        antes = 10                                              # 0,5 s
        def efecto(tics):
            tics = tics[tics >= antes]
            return np.mean([hz[t - antes:t].mean(0) for t in tics], axis=0) - hz.mean(0)
        real = efecto(pr)
        nulo = np.array([efecto((pr + rng.integers(40, len(m) - 40)) % len(m)) for _ in range(200)])
        z = (real - nulo.mean(0)) / (nulo.std(0) + 1e-9)
        # la ganancia y lo que pide el maestro, lo mismo
        gan = np.nan_to_num(d['gan'][m])
        zg = (np.mean([gan[t - antes:t].mean() for t in pr[pr >= antes]]) - gan.mean()) / (gan.std() / np.sqrt(max(1, pr.size)) + 1e-12)
        filas = []
        for f, ks in fam.items():
            zz = z[ks]
            filas.append((np.abs(zz).max(), f, int((np.abs(zz) > 3).sum()), len(ks), claves[ks[int(np.abs(zz).argmax())]], float(zz[np.abs(zz).argmax()])))
        filas.sort(reverse=True)
        print(f"  {lec}: {pr.size} premios; la ganancia antes del premio, z = {zg:+.1f}")
        for zmax, f, n3, n, cual, zv in filas:
            print(f"     {NOM.get(f, f):<34} grupos con |z| > 3: {n3:>2} de {n:<3}  el mayor: {cual} ({zv:+.1f})")
        out[lec] = {f: dict(n3=n3, n=n, mayor=cual, z=zv) for _, f, n3, n, cual, zv in filas}
    with open(os.path.join(DATOS, nombre + '_premio.json'), 'w', encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False, indent=1)


def autoridad(nombre):
    """Con la consigna de un segmento en el tope: cuánto cambian la tasa de M1, las motoneuronas y la intención."""
    d, meta = cargar(nombre)
    E = escala()
    planes = meta['planes']
    res = meta['resultados']
    claves = d['claves']
    k_de = {c: i for i, c in enumerate(claves)}
    base = {}
    print(f"{nombre}: la consigna de M1 en el tope, con el cuerpo suelto (α = 0) y sin aprender")
    for cond, (lec, etiqueta, patron) in enumerate(planes):
        m = d['cond'] == cond
        if not m.any():
            continue
        rel = relevantes(lec)
        qc, g = d['qc'][m], d['g'][m]
        parte = np.mean([x['parte'] for x in res if x['cond'] == cond])
        if not patron:
            base[lec] = dict(qc=np.nanmean(qc, 0), hz=d['hz'][m].mean(0), g=np.nanmean(g, 0),
                             lejos=np.nanmean(np.abs(g - qc), 0))
            print(f"\n{lec}: sin tocar, parte {parte:+.4f}")
            continue
        b = base[lec]
        dq = np.nanmean(qc, 0) - b['qc']
        hz = d['hz'][m].mean(0)
        et = [k_de[k] for k in patron if k in k_de]
        sube = [k_de[k] for k, v in patron.items() if v > 1 and k in k_de]
        baja = [k_de[k] for k, v in patron.items() if v < 1 and k in k_de]
        print(f"{lec}: {etiqueta}: parte {parte:+.4f}")
        print(f"     salida de M1 con consigna 4: {b['hz'][sube].mean():.1f} -> {hz[sube].mean():.1f} Hz; con 0,25: {b['hz'][baja].mean():.1f} -> {hz[baja].mean():.1f} Hz")
        filas = []
        for ch in np.nonzero(rel)[0]:
            if np.isnan(b['lejos'][ch]):
                continue
            filas.append((abs(dq[ch]) / E[ch], CANALES[ch], dq[ch] / E[ch], b['lejos'][ch] / E[ch]))
        filas.sort(reverse=True)
        for _, c, a, lejos in filas[:6]:
            print(f"     {c:<16} la intención cambia {a:+.4f}; el maestro está a {lejos:.3f} ({100 * abs(a) / max(1e-9, lejos):.0f} %)")
        # las motoneuronas que más cambian
        mk = [i for i, c in enumerate(claves) if c.startswith('moto_')]
        dm = hz[mk] - b['hz'][mk]
        orden = np.argsort(-np.abs(dm))[:5]
        print('     motoneuronas: ' + '; '.join(f"{claves[mk[i]][5:]} {b['hz'][mk[i]]:.1f}->{hz[mk[i]]:.1f}" for i in orden))


def error(nombre):
    """La señal de error del cerebelo: ¿dispara la oliva inferior con la carga (lo que el maestro impone menos lo que
    el cerebro manda)?  Y el resto de la cadena: Purkinje, núcleos, núcleo rojo y tálamo motor, con el movimiento
    que impone el maestro."""
    d, meta = cargar(nombre)
    k_de = {c: i for i, c in enumerate(d['claves'])}
    print(f"{nombre}: la vía del error (tasas en ventanas de 1 s; r con la carga del lado del cuerpo que le toca)")
    for li, lec in enumerate(meta['lecciones']):
        m = d['lec'] == li
        g, qc = d['g'][m][:, :20], d['qc'][m][:, :20]
        carga = np.clip(3.0 * (qc - g), -1, 1)
        carga[np.isnan(carga)] = 0.0
        vel = np.abs(np.diff(np.nan_to_num(g), axis=0, prepend=np.nan_to_num(g[:1]))) / DT
        n = (m.sum() // 20) * 20
        def bloques(x):
            return x[:n].reshape(-1, 20, *x.shape[1:]).mean(1)
        print(f"  {lec}:")
        for h, lado in (('I', slice(10, 20)), ('D', slice(0, 10))):        # la oliva izquierda recibe del cuerpo derecho
            ca = bloques(np.abs(carga[:, lado]).sum(1))
            ve = bloques(vel[:, lado].sum(1))
            fila = []
            for clave in ('propio', 'oliva', 'purkinje', 'interp', 'dentado', 'rojo', 'rojop', 'vl', 'm1it'):
                # la propiocepción y la oliva son del lado contrario al hemisferio cerebeloso; se da cada una con su lado
                kk = k_de.get(f"{clave}_{'D' if (clave == 'propio' and h == 'I') else 'I' if clave == 'propio' else h}")
                if kk is None:
                    continue
                x = bloques(d['hz'][m][:, kk])
                r1 = np.corrcoef(x, ca)[0, 1] if ca.std() > 0 and x.std() > 0 else float('nan')
                r2 = np.corrcoef(x, ve)[0, 1] if ve.std() > 0 and x.std() > 0 else float('nan')
                fila.append(f"{clave} {x.mean():.2f} Hz (r carga {r1:+.2f}, r movimiento {r2:+.2f})")
            print(f"     lado {h} · carga media {ca.mean():.2f} · " + ' | '.join(fila))


if __name__ == '__main__':
    {'seguir': seguir, 'premio': premio, 'autoridad': autoridad, 'error': error}[sys.argv[1]](sys.argv[2])
