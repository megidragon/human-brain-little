# -*- coding: utf-8 -*-
"""P111, análisis.

    python p111_analisis.py pulsos SALIDA      cuánto y cuándo mueve cada zona cada eslabón y la articulación
    python p111_analisis.py cadena SALIDA...   de cada grabación de pulsos, la tasa media de cada eslabón con la corriente baja, sin
                                               ella y con la alta, lo que se mueve la articulación, y el temblor en reposo
    python p111_analisis.py lectura SALIDA     qué se puede leer de lo que pide el maestro en cada población
    python p111_analisis.py error SALIDA       cómo llega el error de cada músculo a su oliva y a su Purkinje
"""
import json
import os
import sys

import numpy as np

from p38_imitacion import DATOS

from cerebro.genoma.aprendizaje import ORDEN                    # noqa: E402
from cerebro.genoma.salidas import SEGMENTOS                    # noqa: E402

NQ = [f'{seg}_{l}' for l in 'ID' for seg in SEGMENTOS]


def tasas(z):
    C, tam = z['cuentas'].astype(np.float64), z['tam']
    return np.vstack([np.zeros((1, C.shape[1])), np.diff(C, axis=0)]) / (tam[None, :] * 0.05)


def pulsos(salida):
    z = np.load(os.path.join(DATOS, salida + '.npz'))
    U, F, hz = z['U'].astype(np.float64), z['filas'], tasas(z)
    claves, zonas = [str(x) for x in z['claves']], [str(x) for x in z['zonas']]
    col = {k: i for i, k in enumerate(claves)}
    meta = json.loads(str(z['meta']))
    T = len(U)
    ini = np.nonzero(np.any(np.diff(U, axis=0) != 0, axis=1))[0] + 1        # tic en que cambia la corriente
    ini = ini[(ini > 200) & (ini < T - 24)]
    U0 = U[ini]                                                       # la que se pone en ese tramo

    def efecto(y, k):
        """cambio de y por unidad de corriente (F mV de la entrada), a k tics del cambio, y su error típico."""
        v = y[ini + k]
        v = v - v.mean(0)
        e = U0 - U0.mean(0)
        b = (e * v[:, None]).mean(0) / (e ** 2).mean(0) if v.ndim == 1 else None
        res = v - e @ b
        return b, res.std() / np.sqrt(len(ini) * (e ** 2).mean(0))
    print(f"{salida}: {len(ini)} tramos, corriente ±{meta['fuerza']} en {meta['donde']}")
    print('zona                        eslabones a 0,45 s del cambio (Hz por unidad): propio músculo                 articulación (recorridos): propia, y la mayor de las ajenas')
    qc = F[:, 7:27].astype(np.float64)
    filas = []
    for i, zn in enumerate(zonas):
        h, m = zn.split('.')
        otro = 'D' if h == 'I' else 'I'
        seg, _, tipo = m.rpartition('_')
        if meta['donde'] == 'm1':
            cad = [f"et_{'flex' if tipo == 'flexor' else 'ext'}_{seg}_{h}", f'pm_{m}_{otro}', f'moto_{seg}_{tipo}_{otro}']
            lado = otro
        else:
            cad = [f'pz_{m}_{h}', f'nz_{m}_{h}', f'rz_{m}_{otro}', f'pm_{m}_{h}', f'moto_{seg}_{tipo}_{h}']
            lado = h
        cel = []
        for clave in cad:
            if clave not in col:
                clave = next((c for c in claves if c.startswith(clave.rsplit('_', 1)[0]) and c.endswith(lado)), None)
            b, e = efecto(hz[:, col[clave]], 9)
            cel.append(f'{b[i]:+6.2f}±{e[i]:.2f}')
        j = NQ.index(f'{seg}_{lado}')
        curva = [efecto(qc[:, j], k)[0][i] for k in (1, 3, 5, 9, 13, 19)]
        ee = efecto(qc[:, j], 9)[1][i]
        ajenas = np.array([efecto(qc[:, jj], 9)[0][i] for jj in range(20)])
        filas.append((zn, curva, ee, ajenas))
        a2 = ajenas.copy()
        a2[j] = 0
        k = int(np.argmax(np.abs(a2)))
        print(f"{zn:<24} " + '  '.join(cel) + '   q ' + ' '.join(f'{x:+.3f}' for x in curva) + f' ±{ee:.3f}   {NQ[k]} {a2[k]:+.3f}')
    fl = [f for f in filas if f[0].endswith('_flexor')]
    ex = [f for f in filas if f[0].endswith('_extensor')]
    for n, g in (('flexores', fl), ('extensores', ex)):
        print(n, 'curva media de la articulación propia (0,05 0,15 0,25 0,45 0,65 0,95 s):', np.round(np.mean([f[1] for f in g], 0), 4))


def cadena(*salidas):
    """Mando de una zona sobre su músculo: medias de 0,2 a 0,45 s después de poner cada corriente, de todas las zonas."""
    for sal in salidas:
        z = np.load(os.path.join(DATOS, sal + '.npz'))
        U, hz, F, meta = z['U'], tasas(z), z['filas'], json.loads(str(z['meta']))
        col, T, m1 = {str(k): i for i, k in enumerate(z['claves'])}, len(U), meta['donde'] == 'm1'
        ini = np.nonzero(np.any(np.diff(U, axis=0) != 0, axis=1))[0] + 1
        antes = F[40:ini[0], 7:27] if len(ini) and ini[0] > 100 else None
        ini = ini[(ini > 60) & (ini < T - 12)]
        cad = ('et', 'pm', 'moto') if m1 else ('pz', 'nz', 'rz', 'pm', 'moto')
        ac = {c: [[], [], []] for c in cad + ('q', 'qa')}
        for i, zn in enumerate([str(x) for x in z['zonas']]):
            h, m = zn.split('.')
            otro = 'D' if h == 'I' else 'I'
            seg, _, tipo = m.rpartition('_')
            lado, s = (otro if m1 else h), (1 if tipo == 'flexor' else -1)
            anta = f"moto_{seg}_{'extensor' if tipo == 'flexor' else 'flexor'}_{lado}"
            nom = dict(pz=f'pz_{m}_{h}', nz=f'nz_{m}_{h}', rz=f'rz_{m}_{otro}', pm=f'pm_{m}_{lado}', moto=f'moto_{seg}_{tipo}_{lado}',
                       et=f"et_{'flex' if tipo == 'flexor' else 'ext'}_{seg}_{h}")
            for k, u in enumerate((-1, 0, 1)):
                t = ini[U[ini, i] == u]
                w = (t[:, None] + np.arange(4, 10)[None, :]).ravel()
                for c in cad:
                    ac[c][k].append(hz[w, col[nom[c]]].mean())
                ac['q'][k].append(s * F[w, 7 + NQ.index(f'{seg}_{lado}')].mean())
                ac['qa'][k].append(hz[w, col[anta]].mean())
        nombres = dict(et='salida de M1', pz='Purkinje', nz='núcleo', rz='rojo', pm='premotoras', moto='motoneuronas', q='articulación',
                       qa='motoneuronas del contrario')
        print(f"{sal}: corriente -{meta['fuerza']:g} / 0 / +{meta['fuerza']:g} en {meta['donde']} ({len(ini)} tramos)")
        for c in cad + ('qa', 'q'):
            print(f'  {nombres[c]:<27}' + ' '.join(f'{np.mean(v):8.3f}' for v in ac[c]) + ('  Hz' if c != 'q' else '  recorridos, hacia su lado'))
        if antes is not None:
            mt = [col[k] for k in col if k.startswith('moto_')]
            print(f'  en reposo: temblor {antes.std(0).mean():.3f} (la que más, {NQ[int(antes.std(0).argmax())]}, {antes.std(0).max():.3f}); postura media '
                  f'{np.abs(antes.mean(0)).mean():.3f}; motoneuronas {hz[40:ini[0], mt].mean():.2f} Hz')


def pliegues(n, k=5, hueco=40):
    """tramos seguidos, con un hueco entre lo que ajusta y lo que prueba"""
    b = np.linspace(0, n, k + 1).astype(int)
    for i in range(k):
        te = np.zeros(n, bool)
        te[b[i]:b[i + 1]] = True
        tr = np.ones(n, bool)
        tr[max(0, b[i] - hueco):b[i + 1] + hueco] = False
        yield tr, te


def ajusta(X, Y, lams=(1e1, 1e2, 1e3, 1e4, 1e5)):
    """R2 fuera de muestra de una lectura lineal con cresta, por canal (la mejor cresta, una para todos)."""
    X = (X - X.mean(0)) / (X.std(0) + 1e-6)
    P = {lam: np.zeros_like(Y) for lam in lams}
    for tr, te in pliegues(len(X)):
        mu = Y[tr].mean(0)
        A, B = X[tr], Y[tr] - mu
        if A.shape[1] > A.shape[0]:
            K = A @ A.T
            w, V = np.linalg.eigh(K)
            VB, KT = V.T @ B, (X[te] @ A.T) @ V
            for lam in lams:
                P[lam][te] = KT @ (VB / (w[:, None] + lam)) + mu
        else:
            w, V = np.linalg.eigh(A.T @ A)
            VB, XT = V.T @ (A.T @ B), X[te] @ V
            for lam in lams:
                P[lam][te] = XT @ (VB / (w[:, None] + lam)) + mu
    var = ((Y - Y.mean(0)) ** 2).mean(0)
    r2 = {lam: 1 - ((P[lam] - Y) ** 2).mean(0) / np.maximum(var, 1e-9) for lam in lams}
    mejor = max(lams, key=lambda l: np.mean(np.clip(r2[l][var > 1e-4], -1, 1)))
    return r2[mejor], mejor, var


def filtra(x, tau_tics):
    """media móvil exponencial causal"""
    y = np.zeros_like(x, np.float32)
    a, s = 1 - np.exp(-1 / tau_tics), np.zeros(x.shape[1], np.float32)
    for t in range(len(x)):
        s += a * (x[t] - s)
        y[t] = s
    return y


def lectura(salida):
    z = np.load(os.path.join(DATOS, salida + '.npz'))
    meta = json.loads(str(z['meta']))
    F, hz, G = z['filas'], tasas(z), z['granulo'].astype(np.float32)
    claves, nI = [str(x) for x in z['claves']], int(z['n_I'])
    col = lambda f: np.array([i for i, k in enumerate(claves) if f(k)])
    et = col(lambda k: k.startswith('et_'))
    fil = 2.0
    gr = filtra(G, fil)
    todo = filtra(hz.astype(np.float32), fil)
    fase = {}
    for li, nombre in enumerate(meta['lecciones']):
        m = F[:, 0] == li
        n = int(m.sum())
        q, g = F[m, 7:27].astype(np.float64), F[m, 27:47].astype(np.float64)
        ok = (~np.isnan(g)).mean(0) > 0.95
        ok &= np.nan_to_num(np.nanstd(g, 0)) > 0.02
        g = np.nan_to_num(g[:, ok])
        nq = [NQ[j] for j in np.nonzero(ok)[0]]
        print(f"\n== {nombre}: {n} tics; el maestro mueve {ok.sum()} articulaciones: {' '.join(nq)}")
        X = {}
        X['granulosas I (muestra)'] = gr[m, :nI]
        X['granulosas D (muestra)'] = gr[m, nI:]
        X['granulosas I+D'] = gr[m]
        X['salida de M1 (40 zonas)'] = todo[m][:, et]
        X['premotoras (40)'] = todo[m][:, col(lambda k: k.startswith('pm_'))]
        X['tendones (40)'] = todo[m][:, col(lambda k: k.startswith('ib_'))]
        tiempo = np.arange(n) * 0.05
        w = 2 * np.pi * tiempo / 0.8
        X['reloj del paso (sen, cos)'] = np.stack([np.sin(w), np.cos(w)], 1).astype(np.float32)
        h = 4                                                      # lo que pedirá dentro de 0,2 s
        for k, x in X.items():
            r2, lam, var = ajusta(x[:-h].astype(np.float64), g[h:])
            print(f"  {k:<28} R2 a 0,2 s vista: media {np.mean(np.clip(r2, -1, 1)):+.3f}   " + ' '.join(f'{v:+.2f}' for v in r2) + f'   (cresta {lam:g})')


def error(salida):
    """Con el maestro llevando el cuerpo: tasa de cada eslabón según lo que le falta al músculo por contraerse."""
    z = np.load(os.path.join(DATOS, salida + '.npz'))
    meta = json.loads(str(z['meta']))
    F, hz = z['filas'], tasas(z)
    claves = [str(x) for x in z['claves']]
    col = {k: i for i, k in enumerate(claves)}
    qc, g = F[:, 7:27].astype(np.float64), F[:, 27:47].astype(np.float64)
    b = np.array([-9, 0.02, 0.1, 0.2, 0.3, 0.5, 9])
    print('falta del músculo (recorridos):          ' + ' '.join(f'{x:>12}' for x in ('no falta', '0,02-0,1', '0,1-0,2', '0,2-0,3', '0,3-0,5', '> 0,5')))
    ac = {}
    for j, nq in enumerate(NQ):
        seg, lado = nq.rsplit('_', 1)
        otro = 'D' if lado == 'I' else 'I'
        for tipo, signo in (('flexor', -1.0), ('extensor', 1.0)):
            anta = 'extensor' if tipo == 'flexor' else 'flexor'
            f = signo * (qc[:, j] - g[:, j])
            for nom, clave, ret in (('tendón del antagonista', f'ib_{seg}_{anta}_{lado}', 1), ('oliva de la zona', f'oz_{seg}_{tipo}_{otro}', 1),
                                    ('Purkinje de la zona', f'pz_{seg}_{tipo}_{lado}', 1), ('núcleo de la zona', f'nz_{seg}_{tipo}_{lado}', 1)):
                y = hz[:, col[clave]]
                ok = ~np.isnan(f[:-ret])
                ac.setdefault(nom, []).append((f[:-ret][ok], y[ret:][ok]))
    for nom, l in ac.items():
        x, y = np.concatenate([a for a, _ in l]), np.concatenate([a for _, a in l])
        d = np.digitize(x, b) - 1
        print(f'{nom:<40} ' + ' '.join(f'{y[d == k].mean():7.2f} Hz  ' if (d == k).sum() > 20 else f'{"-":>12}' for k in range(6)))
    x = np.concatenate([a for a, _ in ac['oliva de la zona']])
    print(f'{"parte del tiempo":<40} ' + ' '.join(f'{100 * (np.digitize(x, b) - 1 == k).mean():7.1f} %   ' for k in range(6)))


if __name__ == '__main__':
    dict(pulsos=pulsos, cadena=cadena, lectura=lectura, error=error)[sys.argv[1]](*sys.argv[2:])
