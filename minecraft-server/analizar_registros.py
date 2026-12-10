# -*- coding: utf-8 -*-
"""Resume lo que sintieron e hicieron los bots en los registros del cuidador.

    python analizar_registros.py [CARPETA_REGISTROS] [--desde AAAA-MM-DD] [--sesiones N] [--salida informe.md]

Lee `registros/<fecha>_<bot>.csv` (una fila cada 20 tics, columnas de `Bot.COLUMNAS`) y escribe:

  1. Cada situación (fuera de día, fuera de noche, en el banco, en la cama...): cuánto tiempo y la media
     de la temperatura, el cansancio y las lecturas de ánimo (parabraquial, habénula, dopamina, CRF...).
  2. La compañía: tiempo junto al otro, en contacto y recibiendo caricias; la neurona de la compañía
     según la distancia al otro.
  3. Los bloques puestos: los que pone con la mano guiada por el cuidador y los que pone sin guía.
  4. La evolución por días del cuidador, para ver si algo cambia con la experiencia.
  5. La Madre y los juguetes (registros desde que existe la Madre): tiempo en sus brazos y cerca de ella,
     el ánimo en cada caso, lo que hizo con cada uno, las patadas con la cinta del móvil atada (la pierna
     derecha frente a la izquierda, el paradigma de Rovee) y, con el sonajero, lo que se agita la mano que
     lo lleva frente a la otra.

Una sesión va de un arranque del servidor al siguiente (cada una empieza con su cabecera);
`--sesiones N` se queda con las N últimas, por ejemplo para ver solo lo que vino después de cambiar
de genoma.

Las lecturas de ánimo son tasas medias de unas poblaciones (Hz) o niveles de neuromoduladores
(1 = tono); son una ventana para analizar, no una medida de bienestar.  Solo con numpy.
"""
import argparse
import csv
import glob
import os
import sys

import numpy as np

ANIMO = ('parabraquial', 'habenula', 'dopamina', 'DA_accumbens', 'CRF', 'OXT', 'OPI', 'compania', 'necesidad_social')
CUERPO = ('temperatura', 'piel', 'cansancio', 'piernas', 'espalda')
GUIADO = ('le guía la mano', 'lo pone de cara a la mesa')       # lo que hace el cuidador justo antes de una guía


def leer(carpeta, desde=None, sesiones=None):
    """{bot: dict de columnas (arrays)}, juntando los días en orden.

    Cada sesión del servidor empieza con su cabecera, y las columnas se juntan por nombre (una versión
    del mod puede tener más que otra; lo que falta queda vacío).  En los registros más viejos solo la
    primera sesión del día tenía cabecera: entonces una sesión empieza donde el contador de tics vuelve
    atrás.  `sesiones`: solo las N últimas."""
    por_bot = {}                          # bot -> ([(sesión, {columna: texto})], [cabeceras vistas])
    for ruta in sorted(glob.glob(os.path.join(carpeta, '*.csv'))):
        base = os.path.basename(ruta)[:-4]
        if '_' not in base:
            continue
        fecha, bot = base.split('_', 1)
        if desde and fecha < desde:
            continue
        filas, cabeceras = por_bot.setdefault(bot, ([], []))
        ses = filas[-1][0] if filas else 0
        cab, tic_antes = None, None
        with open(ruta, encoding='utf-8') as f:
            for r in csv.reader(f):
                if r and r[0] == 'tic':
                    cab, tic_antes = r, None
                    ses += 1
                    if cab not in cabeceras:
                        cabeceras.append(cab)
                    continue
                if cab is None or len(r) != len(cab):
                    continue                  # una fila cortada, o de otra versión sin su cabecera
                fila = dict(zip(cab, r))
                try:
                    tic = float(fila['tic'])
                except ValueError:
                    continue
                if tic_antes is not None and tic < tic_antes:
                    ses += 1
                tic_antes = tic
                filas.append((ses, fila))
    salida = {}
    for bot, (filas, cabeceras) in por_bot.items():
        if sesiones and filas:
            ultima = filas[-1][0]
            filas = [x for x in filas if x[0] > ultima - sesiones]
        if not filas:
            continue
        nombres = []
        for cab in cabeceras:
            nombres += [n for n in cab if n not in nombres]
        cols = {}
        for nombre in nombres:
            v = [fila.get(nombre, '') for _, fila in filas]
            try:
                cols[nombre] = np.array([float(x) if x != '' else np.nan for x in v])
            except ValueError:
                cols[nombre] = np.array(v, dtype=object)
        salida[bot] = cols
    return salida


def situaciones(c):
    """Etiqueta de cada fila: dónde está y en qué postura."""
    hora = c['hora'] % 24000
    noche = (hora >= 13000) & (hora < 23000)
    dentro = c['encierro'] >= 0.5
    postura = c['postura']
    etiqueta = np.empty(len(hora), dtype=object)
    etiqueta[:] = 'fuera, de día'
    etiqueta[~dentro & noche] = 'fuera, de noche'
    etiqueta[dentro & (postura == 'de_pie')] = 'dentro, de pie'
    etiqueta[(postura == 'sentado') & ~dentro] = 'sentado fuera'
    etiqueta[(postura == 'sentado') & dentro & (c['respaldo'] == 1)] = 'dentro, en el banco'
    etiqueta[(postura == 'tumbado') & (c['cama'] == 1)] = 'en la cama'
    etiqueta[(postura == 'tumbado') & (c['cama'] != 1)] = 'tumbado fuera de la cama'
    return etiqueta


def dias(c):
    """Número de día de cada fila: sube cuando la hora vuelve atrás (amanecer o un `time set`)."""
    hora = c['hora'] % 24000
    salto = np.concatenate([[0], (np.diff(hora) < -12000).astype(int)])
    return np.cumsum(salto)


def media(x, m):
    return float(np.nanmean(x[m])) if m.any() else float('nan')


def informe(datos, segundos_fila=1.0):
    L = []
    w = L.append
    for bot, c in sorted(datos.items()):
        n = len(c['tic'])
        w(f'## {bot}\n')
        w(f'{n} filas (una cada 20 tics: {n * segundos_fila / 60:.0f} minutos de juego a velocidad normal).\n')
        # ---- 1. situaciones
        et = situaciones(c)
        w('### Cómo está en cada situación\n')
        w('| Situación | Tiempo | Central °C | Piel °C | Cansancio | Parabraquial | Habénula | Dopamina (ATV) | DA accumbens | CRF | OXT |')
        w('|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|')
        for s in ('fuera, de día', 'fuera, de noche', 'sentado fuera', 'dentro, de pie', 'dentro, en el banco',
                  'en la cama', 'tumbado fuera de la cama'):
            m = et == s
            if not m.any():
                continue
            w(f'| {s} | {m.sum() * segundos_fila / 60:.1f} min | {media(c["temperatura"], m):.2f} | {media(c["piel"], m):.1f} | '
              f'{media(c["cansancio"], m):.2f} | {media(c["parabraquial"], m):.2f} | {media(c["habenula"], m):.2f} | '
              f'{media(c["dopamina"], m):.2f} | {media(c["DA_accumbens"], m):.3f} | {media(c["CRF"], m):.3f} | '
              f'{media(c["OXT"], m):.3f} |')
        caliente, frio = c['temperatura'] > 38.0, c['temperatura'] < 36.0
        w(f'\nTemperatura central: de {np.nanmin(c["temperatura"]):.2f} a {np.nanmax(c["temperatura"]):.2f} °C; '
          f'por encima de 38 °C el {100 * caliente.mean():.1f} % del tiempo y por debajo de 36 °C el '
          f'{100 * frio.mean():.1f} %.\n')
        # ---- 2. compañía
        d = c['distancia']
        junto, lejos = d < 1.5, d > 3.0
        contacto = c['contactos_bot'] > 0
        caricia = c['caricia'] > 0.01
        w('### Con el otro\n')
        w(f'- A menos de 1,5 m el {100 * junto.mean():.0f} % del tiempo; tocándose el {100 * contacto.mean():.0f} %; '
          f'recibiendo caricias el {100 * caricia.mean():.1f} %.')
        w('- La neurona de la compañía (Hz) y la de la necesidad social, según dónde está el otro:\n')
        w('| | Compañía | Necesidad social | Habénula | Dopamina (ATV) |')
        w('|---|---:|---:|---:|---:|')
        for nombre, m in (('lejos (> 3 m)', lejos), ('cerca, sin tocarse', junto & ~contacto),
                          ('tocándose', contacto & ~caricia), ('recibiendo caricias', caricia)):
            if m.any():
                w(f'| {nombre} ({100 * m.mean():.0f} %) | {media(c["compania"], m):.2f} | '
                  f'{media(c["necesidad_social"], m):.2f} | {media(c["habenula"], m):.2f} | {media(c["dopamina"], m):.2f} |')
        # ---- 3. bloques
        b = c['bloques']
        sube = np.concatenate([[0.0], np.diff(b)])
        sube[sube < 0] = 0          # el contador vuelve a 0 al reiniciar el servidor
        que = c['cuidador']
        guiado = np.zeros(n, bool)
        tsg = c.get('tics_sin_guia')
        for i in np.nonzero(sube > 0)[0]:
            v = tsg[max(0, i - 1):i + 1] if tsg is not None else np.array([np.nan])
            if np.isfinite(v).any():                     # la mano iba guiada en los últimos 5 s
                guiado[i] = np.nanmin(v) < 100
            else:                                        # registros antiguos: lo que hacía el cuidador
                ventana = que[max(0, i - 6):i + 1]
                guiado[i] = any(any(g in str(x) for g in GUIADO) for x in ventana)
        total, con_guia = int(sube.sum()), int(sube[guiado].sum())
        w(f'\n### Bloques puestos\n\n{total} en total: {con_guia} con la mano guiada por el cuidador y '
          f'{total - con_guia} sin guía.\n')
        # ---- 4. por días
        dia = dias(c)
        if dia.max() > 0:
            w('### Día a día\n')
            w('| Día | Horas de juego | Bloques sin guía | Compañía cerca sin tocarse | Parabraquial fuera de noche | '
              'Parabraquial en el banco | Central máx. °C |')
            w('|---:|---:|---:|---:|---:|---:|---:|')
            for k in range(int(dia.max()) + 1):
                m = dia == k
                sg = int(sube[m & ~guiado].sum())
                w(f'| {k} | {m.sum() * segundos_fila / 3600:.2f} | {sg} | {media(c["compania"], m & junto & ~contacto):.2f} | '
                  f'{media(c["parabraquial"], m & (et == "fuera, de noche")):.2f} | '
                  f'{media(c["parabraquial"], m & (et == "dentro, en el banco")):.2f} | {np.nanmax(c["temperatura"][m]):.2f} |')
        w('')
        madre(c, w, segundos_fila)
    return '\n'.join(L)


# lo que hace la Madre (la columna «cuidador» empieza por «Madre: ...» mientras hace algo con él)
ACTIVIDADES = (('en brazos o yendo a por él', ('coge', 'va a por', 'lleva a', 'deja a')), ('biberón', ('biberón', 'palmaditas')),
               ('consuelo', ('mece', 'consolar', 'que llora')), ('paseo', ('paseo', 'enseñarles')), ('cucú-tras', ('cucú',)),
               ('juguete delante de los ojos', ('juguete',)), ('canción con saltitos', ('saltitos',)), ('masaje', ('masaje',)),
               ('sonajero', ('sonajero',)), ('móvil de la cuna', ('móvil',)), ('nana', ('nana', 'mejilla')), ('siesta', ('siesta',)),
               ('secarlo', ('toalla', 'secar')), ('calentarlo en brazos', ('calienta', 'frío')), ('el jersey', ('jersey', 'abrigar')))


def madre(c, w, segundos_fila=1.0):
    """Sección 5: la Madre y los juguetes (si el registro tiene sus columnas)."""
    if 'madre' not in c or not np.isfinite(c['madre']).any():
        return
    d = c['madre']
    con = np.isfinite(d) & (d >= 0)
    if not con.any():
        return
    brazos = con & (c['en_brazos'] == 1)
    cerca = con & ~brazos & (d < 1.5)
    lejos = con & ~brazos & (d > 3.0)
    w('### La Madre\n')
    w(f'Con la Madre en el mundo {con.sum() * segundos_fila / 60:.0f} min: en sus brazos el {100 * brazos.sum() / con.sum():.0f} %, '
      f'cerca de ella (< 1,5 m) el {100 * cerca.sum() / con.sum():.0f} % y lejos (> 3 m) el {100 * lejos.sum() / con.sum():.0f} %.\n')
    w('| | Compañía | Habénula | Dopamina (ATV) | DA accumbens | OXT | CRF | Voz |')
    w('|---|---:|---:|---:|---:|---:|---:|---:|')
    for nombre, m in (('en sus brazos', brazos), ('cerca de ella', cerca), ('lejos de ella', lejos)):
        if m.any():
            w(f'| {nombre} | {media(c["compania"], m):.2f} | {media(c["habenula"], m):.2f} | {media(c["dopamina"], m):.2f} | '
              f'{media(c["DA_accumbens"], m):.3f} | {media(c["OXT"], m):.3f} | {media(c["CRF"], m):.3f} | {media(c["voz"], m):.3f} |')
    que = np.array([str(x) for x in c['cuidador']], dtype=object)
    con_ella = np.array([x.startswith('Madre:') for x in que])
    filas = []
    for nombre, claves in ACTIVIDADES:
        m = con_ella & np.array([any(k in x for k in claves) for x in que])
        if m.any():
            filas.append(f'{nombre} {m.sum() * segundos_fila / 60:.1f} min')
    if filas:
        w('\nLo que hizo con él: ' + '; '.join(filas) + '.\n')
    # el móvil: la pierna atada (la derecha) frente a la otra, con la cinta y sin ella (tumbado en la cama)
    if 'movil' in c and np.nansum(c['movil'] == 1) > 0:
        atado = c['movil'] == 1
        libre = (c['postura'] == 'tumbado') & (c['cama'] == 1) & ~atado & ((c['hora'] % 24000) < 13000)
        sesion = np.concatenate([[0], (np.diff(atado.astype(int)) == 1).astype(int)]).cumsum()
        w('### El móvil de la cuna\n')
        w('Lo que se mueve la pierna derecha, la de la cinta, y la izquierda: el tobillo respecto de la cadera, en m/s y en '
          'ventanas de 200 ms (la cinta tira del móvil por encima de 0,4 m/s). Si aprende la contingencia, la derecha patea '
          'más que la izquierda y más que sin cinta (Rovee y Rovee, 1969).\n')
        w('| | Minutos | Derecha | Izquierda | Derecha / izquierda |')
        w('|---|---:|---:|---:|---:|')
        if libre.any():
            pd, pi = media(c['patada_D'], libre), media(c['patada_I'], libre)
            w(f'| en la cama, sin cinta (de día) | {libre.sum() * segundos_fila / 60:.1f} | {pd:.3f} | {pi:.3f} | {pd / pi if pi > 0 else float("nan"):.2f} |')
        for k in np.unique(sesion[atado]):
            m = atado & (sesion == k)
            pd, pi = media(c['patada_D'], m), media(c['patada_I'], m)
            w(f'| con la cinta, vez {k} | {m.sum() * segundos_fila / 60:.1f} | {pd:.3f} | {pi:.3f} | {pd / pi if pi > 0 else float("nan"):.2f} |')
        w('')
    # el sonajero: la mano que lo lleva frente a la otra, en cada vez que se lo da
    lado = np.array([str(x) for x in c['mano_sonajero']], dtype=object) if 'mano_sonajero' in c else None
    if lado is not None and 'mano_I' in c and np.isin(lado, ('I', 'D')).any():
        lleva = np.isin(lado, ('I', 'D'))
        sesion = np.concatenate([[0], (np.diff(lleva.astype(int)) == 1).astype(int)]).cumsum()
        w('### El sonajero\n')
        w('Lo que se agita la mano que lleva el sonajero y la otra: la mano respecto del hombro, en m/s y en ventanas de '
          '200 ms (suena por encima de 0,8 m/s; antes del 10 de diciembre, de 0,6). Si aprende la contingencia, la mano del sonajero se agita más que la otra.\n')
        w('| | Minutos | Sonidos por minuto | La mano que lo lleva | La otra | Cociente |')
        w('|---|---:|---:|---:|---:|---:|')
        for k in np.unique(sesion[lleva]):
            m = lleva & (sesion == k)
            ld = lado[m][0]
            a, b = media(c['mano_' + ld], m), media(c['mano_' + ('I' if ld == 'D' else 'D')], m)
            minutos = m.sum() * segundos_fila / 60
            sonidos = np.nansum(c['sonajero'][m]) / minutos if minutos > 0 else float('nan')
            w(f'| vez {k} ({"derecha" if ld == "D" else "izquierda"}) | {minutos:.1f} | {sonidos:.0f} | {a:.3f} | {b:.3f} | '
              f'{a / b if b > 0 else float("nan"):.2f} |')
        w('')
    elif 'sonajero' in c:                   # registros de antes de las columnas de las manos
        total = int(np.nansum(c['sonajero']))
        con_sonajero = np.array(['sonajero' in x for x in que])
        if total or con_sonajero.any():
            minutos = con_sonajero.sum() * segundos_fila / 60
            w(f'\nEl sonajero sonó {total} veces' + (f' ({total / minutos:.1f} por minuto con él en la mano)' if minutos > 0 else '') + '.\n')


def main(argv=None):
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass
    aqui = os.path.dirname(os.path.abspath(__file__))
    p = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    p.add_argument('carpeta', nargs='?', default=os.path.join(aqui, 'registros'))
    p.add_argument('--desde', help='primera fecha (AAAA-MM-DD) que se lee')
    p.add_argument('--sesiones', type=int, help='solo las N últimas sesiones del servidor')
    p.add_argument('--salida', help='escribe el informe en este archivo Markdown')
    a = p.parse_args(argv)
    datos = leer(a.carpeta, a.desde, a.sesiones)
    if not datos:
        print(f'no hay registros en {a.carpeta}')
        return 1
    texto = '# Registros del cuidador\n\n' + informe(datos)
    if a.salida:
        with open(a.salida, 'w', encoding='utf-8', newline='\n') as f:
            f.write(texto)
        print(f'informe en {a.salida}')
    else:
        print(texto)
    return 0


if __name__ == '__main__':
    sys.exit(main())
