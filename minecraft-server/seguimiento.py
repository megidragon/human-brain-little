# -*- coding: utf-8 -*-
"""
Seguimiento de lo que hace un bot en el mundo, sin mirarlo: si sale a pasear y vuelve a casa, si
saca comida del cofre y come cuando tiene hambre, si se sienta, si se acuesta en la cama y si duerme.

Junta dos fuentes:
- el registro del servidor (logs/latest.log y los logs/AAAA-MM-DD-N.log.gz del día), con los sucesos
  que apunta el mod: sale de casa, vuelve a casa (cuánto tiempo fuera y hasta dónde llegó), se aleja,
  se sienta, se tumba en la cama, se levanta, saca del cofre, se mete en la boca, traga, tiene
  hambre, está saciado, se duerme, se despierta, recibe daño, reaparece;
- el registro por segundos de registros/AAAA-MM-DD_NOMBRE.csv: dónde está, la postura, si está en
  la cama, la vigilia.  Con él se miden los tiempos: dentro y fuera de casa, sentado, en la cama,
  dormido.

    python seguimiento.py --bot Claudio                    # hoy
    python seguimiento.py --bot Claudio --dia 2026-12-13 --cronologia
    python seguimiento.py --bot Claudio --desde 17:00      # solo desde esa hora (del registro del servidor)
"""
import argparse
import csv
import datetime
import glob
import gzip
import io
import json
import os
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))

SUCESOS = [
    ('sale', re.compile(r'sale de casa$')),
    ('vuelve', re.compile(r'vuelve a casa: (\d+) s fuera; llegó a ([\d.]+) m')),
    ('en_casa', re.compile(r'está en casa$')),
    ('fuera', re.compile(r'está fuera de casa, a ([\d.]+) m')),
    ('aleja', re.compile(r'se aleja: ([\d.]+) m')),
    ('sienta', re.compile(r'se sienta \((.*)\)$')),
    ('tumba', re.compile(r'se tumba(.*)\((.*)\)$')),
    ('levanta', re.compile(r'se levanta$')),
    ('cofre', re.compile(r'saca del cofre (\S+)')),
    ('boca', re.compile(r'se mete en la boca: (.*)$')),
    ('traga', re.compile(r'traga: (.*) \(comida de Minecraft (\d+) -> (\d+) de 20\)')),
    ('hambre', re.compile(r'tiene hambre \(comida de Minecraft (\d+) de 20\)')),
    ('saciado', re.compile(r'está saciado')),
    ('duerme', re.compile(r'se duerme \((.*)\)$')),
    ('despierta', re.compile(r'se despierta \((.*); durmió (\d+) min\)')),
    ('dano', re.compile(r'recibe ([\d.]+) de daño')),
    ('reaparece', re.compile(r'reaparece en')),
    ('conectado', re.compile(r'^Cerebro de \S+ conectado')),
]
LINEA = re.compile(r'^\[(\d\d):(\d\d):(\d\d)\] \[[^\]]+\]: (.*)$')


def leer_logs(dia):
    """Las líneas del registro del servidor de ese día, en orden: (segundos del día, texto)."""
    logs = os.path.join(AQUI, 'logs')
    fuentes = sorted(glob.glob(os.path.join(logs, f'{dia}-*.log.gz')),
                     key=lambda r: int(re.search(r'-(\d+)\.log\.gz$', r).group(1)))
    textos = []
    for r in fuentes:
        with gzip.open(r, 'rb') as f:
            textos.append(f.read().decode('utf-8', 'replace'))
    hoy = datetime.date.today().isoformat()
    ultimo = os.path.join(logs, 'latest.log')
    if os.path.exists(ultimo) and (dia == hoy or datetime.date.fromtimestamp(os.path.getmtime(ultimo)).isoformat() == dia):
        with open(ultimo, 'rb') as f:
            textos.append(f.read().decode('utf-8', 'replace'))
    lineas = []
    for texto in textos:
        for l in texto.splitlines():
            m = LINEA.match(l)
            if m:
                lineas.append((int(m.group(1)) * 3600 + int(m.group(2)) * 60 + int(m.group(3)), m.group(4)))
    return lineas


def sucesos(lineas, bot, desde):
    out = []
    for s, texto in lineas:
        if s < desde:
            continue
        if re.search(rf'cerebro traer {re.escape(bot)}\b', texto):
            out.append((s, 'traido', (), texto))       # lo han llevado a mano: no cuenta como volver solo
            continue
        if texto.startswith(bot + ' '):
            resto = texto[len(bot) + 1:]
        elif texto.startswith(f'Cerebro de {bot} '):
            resto = texto
        else:
            continue
        for clave, rx in SUCESOS:
            m = rx.search(resto)
            if m:
                out.append((s, clave, m.groups(), resto))
                break
    return out


def hora(s):
    return f'{s // 3600:02d}:{s // 60 % 60:02d}:{s % 60:02d}'


def leer_registro(dia, bot, casa):
    """Segundos (filas) del registro por segundos, con dentro/fuera, postura, cama y vigilia."""
    ruta = os.path.join(AQUI, 'registros', f'{dia}_{bot}.csv')
    if not os.path.exists(ruta):
        return None
    filas, cab = [], None
    with open(ruta, encoding='utf-8', errors='replace') as f:
        for fila in csv.reader(f):
            if fila and fila[0] == 'tic':
                cab = fila
                continue
            if cab is None or len(fila) != len(cab):
                continue
            d = dict(zip(cab, fila))
            try:
                x, y, z = float(d['x']), float(d['y']), float(d['z'])
            except ValueError:
                continue
            dentro = None
            if casa:
                dentro = casa['x'] + 1 <= x <= casa['x'] + 8 and casa['z'] + 1 <= z <= casa['z'] + 6 and casa['y'] <= y <= casa['y'] + 4
            vig = d.get('vigilia', '')
            filas.append(dict(dentro=dentro, postura=d.get('postura', ''), cama=d.get('cama') == '1',
                              vigilia=float(vig) if vig not in ('', None) else None,
                              x=x, z=z, cuidador=d.get('cuidador', '')))
    return filas


def veces(n):
    return '1 vez' if n == 1 else f'{n} veces'


def minutos(n):
    return f'{n / 60:.1f} min'


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--bot', required=True)
    p.add_argument('--dia', default=datetime.date.today().isoformat(), help='AAAA-MM-DD (hoy)')
    p.add_argument('--desde', default='00:00', help='HH:MM: sucesos del registro del servidor desde esa hora')
    p.add_argument('--cronologia', action='store_true', help='lista también cada suceso con su hora')
    a = p.parse_args(argv)
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    h, m = (int(v) for v in a.desde.split(':'))
    desde = h * 3600 + m * 60
    casa = None
    try:
        with open(os.path.join(AQUI, 'config', 'cerebro.json'), encoding='utf-8') as f:
            casa = json.load(f).get('casa')
    except (OSError, ValueError):
        pass

    ev = sucesos(leer_logs(a.dia), a.bot, desde)
    print(f'# Seguimiento de {a.bot}, {a.dia} (desde las {a.desde})\n')
    if not ev:
        print('No hay sucesos suyos en el registro del servidor.')
    else:
        print(f'Del registro del servidor: {len(ev)} sucesos, de las {hora(ev[0][0])} a las {hora(ev[-1][0])}.\n')
    por = {}
    for s, k, g, t in ev:
        por.setdefault(k, []).append((s, g))

    # ---- paseos
    salidas, vueltas = por.get('sale', []), por.get('vuelve', [])
    print('## Pasear y volver a casa\n')
    traidos = [s for s, g in por.get('traido', [])]

    def fue_traido(s):
        return any(0 <= s - t <= 3 for t in traidos)
    solas = [v for v in vueltas if not fue_traido(v[0])]
    print(f'- Sale de casa {veces(len(salidas))} y vuelve por su pie {veces(len(solas))}'
          + (f'; lo llevaron dentro con `cerebro traer` {veces(len(vueltas) - len(solas))}' if len(solas) < len(vueltas) else '') + '.')
    for s, g in vueltas:
        print(f'  - vuelve a las {hora(s)}: {int(g[0]) // 60} min {int(g[0]) % 60} s fuera, llegó a {float(g[1]):.1f} m de la casa'
              + (' (lo trajeron, no volvió solo)' if fue_traido(s) else ''))
    ultimo_casa = [e for e in ev if e[1] in ('sale', 'vuelve', 'en_casa', 'fuera')]
    if ultimo_casa and ultimo_casa[-1][1] in ('sale', 'fuera'):
        lejos = max([float(g[0]) for s, g in por.get('aleja', []) if s >= ultimo_casa[-1][0]] or [0.0])
        print(f'- Al final está fuera desde las {hora(ultimo_casa[-1][0])}' + (f', y llegó a alejarse {lejos:.0f} m.' if lejos else '.'))
    print()

    # ---- comer
    print('## Comer\n')
    print(f'- Saca comida del cofre {veces(len(por.get("cofre", [])))}; se mete algo en la boca {veces(len(por.get("boca", [])))}; '
          f'traga {veces(len(por.get("traga", [])))}.')
    for s, g in por.get('traga', []):
        print(f'  - {hora(s)}: traga {g[0]} (comida de Minecraft {g[1]} → {g[2]})')
    tragos = [s for s, g in por.get('traga', [])]
    for s, g in por.get('hambre', []):
        despues = [x for x in tragos if x >= s]
        print(f'- Tiene hambre a las {hora(s)} (comida {g[0]} de 20): '
              + (f'come {minutos(despues[0] - s)} después.' if despues else 'no come después.'))
    print()

    # ---- sentarse, la cama, dormir
    print('## Sentarse, acostarse y dormir\n')
    sentadas = por.get('sienta', [])
    camas = [x for x in por.get('tumba', []) if 'cama' in x[1][0]]
    print(f'- Se sienta {veces(len(sentadas))}' + (': ' + ', '.join(sorted({g[0] for s, g in sentadas})) if sentadas else '') + '.')
    print(f'- Se tumba en la cama {veces(len(camas))}; en otro sitio, {veces(len(por.get("tumba", [])) - len(camas))}.')
    # El diario apunta cada cruce de la vigilia; un despertar de menos de 1 min no parte el sueño en dos.
    ciclo = sorted([(s, 'duerme', g) for s, g in por.get('duerme', [])]
                   + [(s, 'despierta', g) for s, g in por.get('despierta', [])])
    tramos, breves = [], 0                     # [inicio, dónde, fin]; fin None: sigue dormido
    for s, k, g in ciclo:
        if k == 'duerme':
            if tramos and tramos[-1][2] is not None and tramos[-1][0] is not None and s - tramos[-1][2] < 60:
                tramos[-1][2] = None
                breves += 1
            else:
                tramos.append([s, g[0], None])
        elif tramos and tramos[-1][2] is None:
            tramos[-1][2] = s
        else:
            tramos.append([None, g[0], s])        # ya dormía antes de --desde
    print(f'- Se duerme {veces(len(tramos))}'
          + (f'; dentro de esos sueños se despierta un momento (menos de 1 min) {veces(breves)}' if breves else '') + '.')
    for ini, donde, fin in tramos:
        desde_ = hora(ini) if ini is not None else 'antes'
        if fin is None:
            print(f'  - desde las {desde_} ({donde}): sigue dormido')
        else:
            print(f'  - de las {desde_} a las {hora(fin)} ({donde})' + (f': {minutos(fin - ini)}' if ini is not None else ''))
    otros = [(k, len(por.get(k, []))) for k in ('dano', 'reaparece', 'conectado') if por.get(k)]
    if otros:
        nombres = {'dano': 'recibe daño', 'reaparece': 'muere y reaparece', 'conectado': 'se conecta su cerebro'}
        print('- Otros: ' + ', '.join(f'{nombres[k]} {veces(n)}' for k, n in otros) + '.')
    print()

    # ---- tiempos, del registro por segundos
    filas = leer_registro(a.dia, a.bot, casa)
    print('## Tiempos (registro por segundos)\n')
    if not filas:
        print(f'No hay registros/{a.dia}_{a.bot}.csv.')
    else:
        n = len(filas)
        dentro = sum(1 for f in filas if f['dentro'])
        sentado = sum(1 for f in filas if f['postura'] == 'sentado')
        tumbado = sum(1 for f in filas if f['postura'] == 'tumbado')
        cama = sum(1 for f in filas if f['cama'])
        con_v = [f for f in filas if f['vigilia'] is not None]
        dormido = [f for f in con_v if f['vigilia'] < 0.3]
        print(f'- Registrado: {minutos(n)} (el día entero, sin el filtro de --desde).')
        if casa:
            print(f'- Dentro de casa: {minutos(dentro)} ({100 * dentro / n:.0f} %); fuera: {minutos(n - dentro)}.')
            cx, cz = casa['x'] + 4.5, casa['z'] + 3.5
            lejos = max(((f['x'] - cx) ** 2 + (f['z'] - cz) ** 2) ** 0.5 for f in filas)
            print(f'- Lo más lejos que estuvo del centro de la casa: {lejos:.1f} m.')
        print(f'- Sentado: {minutos(sentado)}; tumbado: {minutos(tumbado)}, {minutos(cama)} de ello en la cama.')
        if con_v:
            en_cama = sum(1 for f in dormido if f['cama'])
            print(f'- Dormido (vigilia < 0,3): {minutos(len(dormido))} ({100 * len(dormido) / len(con_v):.0f} %), '
                  f'{minutos(en_cama)} de ello en la cama.')
    print()

    if a.cronologia and ev:
        print('## Cronología\n')
        for s, k, g, t in ev:
            print(f'- {hora(s)}  {t}')


if __name__ == '__main__':
    main()
