# -*- coding: utf-8 -*-
"""
Versiones de los cerebros: guardar el código del cerebro y los cerebros de los bots tal como están,
y volver a montarlos en el servidor de Minecraft más tarde.

    python versiones.py lista
    python versiones.py guardar NOMBRE [--bots Ana Beto] [--nota TEXTO]
    python versiones.py montar VERSION [BOT ...] [--como NOMBRE]
    python versiones.py codigo [VERSION] [--forzar]
    python versiones.py nuevo NOMBRE [--escala 0.02] [--semilla 1] [--plasticidad F] [--deglucion M] [--hilos N]
                                     [--dispositivo cpu|gpu]
    python versiones.py clonar ORIGEN NOMBRE
    python versiones.py quitar NOMBRE
    python versiones.py volver NOMBRE
    python versiones.py adaptar [BOT ...]

Una versión es la carpeta versiones/NOMBRE/:

    codigo/cerebro/    el paquete de Python del cerebro tal como estaba (con el genoma)
    mod/               el mod de Minecraft con el que vivieron
    cerebros/BOT/      el cerebro entero de cada bot (sinapsis, química, lo aprendido) y su cuerpo
    version.json       la ficha: fecha, commit, firma del genoma, edad y ajustes de cada bot
    LEEME.md           la misma ficha, para leer

lista     las versiones guardadas y si el código con que arrancan ahora los cerebros puede cargarlas.
guardar   copia el código, el mod y el último estado guardado de cada bot (por omisión, todos los de
          config/cerebro.json que llevan red: no los que mueve otro programa, como el Maestro).  Vale con el servidor en marcha: entonces copia el último guardado
          (cada 10 minutos, o al momento con /cerebro guardar) y, si un cerebro se guarda mientras
          lo copia, lo vuelve a copiar.
montar    con el servidor parado: pone el cerebro de la versión en cerebros/NOMBRE/ultimo (el que
          hubiera pasa a cerebros/NOMBRE/anterior_FECHA) y añade el bot a config/cerebro.json si no
          estaba.  Antes comprueba que el código con que arrancan los cerebros lo puede cargar.
codigo    con el servidor parado: los cerebros arrancarán con el código de esa versión (raiz en
          config/cerebro.json); sin VERSION, con el del repositorio.

Y para los bots del servidor, también con el servidor parado:

nuevo     un bot nuevo con un cerebro recién desarrollado: el de la plantilla de su escala y su semilla
          (resultados/estado_adulto_E o _E_sS; si no está, el cerebro se desarrolla al arrancar).
          --dispositivo: dónde corre su red, cpu (por omisión) o gpu (una tarjeta NVIDIA con CUDA).
clonar    un bot nuevo con una copia del cerebro guardado de otro (cerebros/ORIGEN/ultimo), con todo
          lo que había aprendido; desde ahí, cada uno sigue por su cuenta.
quitar    lo saca de config/cerebro.json: no vuelve al arrancar.  Su cerebro se queda en cerebros/NOMBRE.
volver    lo vuelve a poner, con el cerebro que tenía guardado.
adaptar   pasa el cerebro guardado de los bots (por omisión, todos los que llevan red) al genoma del código con que
          arrancan, si el cambio no tocó la estructura de la red: recalibra los núcleos del interruptor
          sueño-vigilia y conserva lo aprendido (cerebro/adaptar.py).  El que tenía queda en
          cerebros/NOMBRE/anterior_FECHA.

Si el nombre ya tenía un cerebro guardado (de un bot quitado), «nuevo» y «clonar» lo apartan a
cerebros/NOMBRE/anterior_FECHA.  Lo usa también el panel de control (panel/).

Se ejecuta desde minecraft-server/ (--servidor CARPETA para otra carpeta de servidor).
Ver docs/MINECRAFT.md, «Elegir y montar un cerebro».
"""
import argparse
import datetime
import glob
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
NOMBRE_VERSION = re.compile(r'[A-Za-z0-9][A-Za-z0-9_.\-]{0,63}')
NOMBRE_BOT = re.compile(r'[A-Za-z0-9_]{3,16}')            # como el de un jugador (Bots.nombreValido)
IGNORAR_CODIGO = shutil.ignore_patterns('__pycache__', '*.pyc', '*.nbi', '*.nbc')
AJUSTES_BOT = ('hilos', 'deglucion', 'color', 'plasticidad', 'dispositivo')
AJUSTES_MUNDO = ('dtMs', 'compresion', 'gradosPorPixel', 'ticsPorImagen', 'alcanceVista', 'cuidar', 'madre')


class Error(Exception):
    pass


# ======================================================================== la carpeta del servidor

def ruta_config(srv):
    return os.path.join(srv, 'config', 'cerebro.json')


def leer_config(srv):
    ruta = ruta_config(srv)
    if not os.path.exists(ruta):
        raise Error(f'no hay {ruta}: arranca el servidor una vez para que el mod la cree')
    with open(ruta, encoding='utf-8') as f:
        cfg = json.load(f)
    if cfg.get('bots') is None:
        cfg['bots'] = []
    return cfg


def escribir_config(srv, cfg):
    ruta = ruta_config(srv)
    tmp = ruta + '.tmp'
    with open(tmp, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(cfg, f, ensure_ascii=False, indent=2)
    os.replace(tmp, ruta)


def raiz_codigo(srv, cfg):
    """La carpeta desde la que el mod arranca los cerebros: la que contiene el paquete cerebro."""
    return os.path.normpath(os.path.join(srv, cfg.get('raiz') or '..'))


def rel(srv, ruta):
    """La ruta desde la carpeta del servidor, o entera si queda fuera (salvo la raíz del repositorio, ..)."""
    try:
        r = os.path.relpath(ruta, srv).replace(os.sep, '/')
    except ValueError:                  # en otra unidad
        r = '../'
    return r if r == '..' or not r.startswith('../') else os.path.abspath(ruta).replace(os.sep, '/')


def de(srv, ruta):
    """«del repositorio» o «de versiones/X/codigo»: de dónde es un código."""
    r = rel(srv, ruta)
    return 'del repositorio' if r == '..' else f'de {r}'


def bloqueado(ruta):
    """True si otro proceso tiene bloqueado el archivo (el servidor bloquea session.lock mientras vive)."""
    try:
        fd = os.open(ruta, os.O_RDWR)
    except PermissionError:
        return True
    except OSError:
        return False
    try:
        if os.name == 'nt':
            import msvcrt
            try:
                msvcrt.locking(fd, msvcrt.LK_NBLCK, 1)
            except OSError:
                return True
            msvcrt.locking(fd, msvcrt.LK_UNLCK, 1)
        else:
            import fcntl
            try:
                fcntl.lockf(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except OSError:
                return True
            fcntl.lockf(fd, fcntl.LOCK_UN)
        return False
    finally:
        os.close(fd)


def en_marcha(srv):
    return any(bloqueado(p) for p in glob.glob(os.path.join(srv, '*', 'session.lock')))


def exigir_parado(srv):
    if en_marcha(srv):
        raise Error('el servidor está en marcha. Páralo antes (stop en la consola): al parar, cada cerebro '
                    'se guarda en cerebros/NOMBRE/ultimo y pisaría lo que se montara')


def carpeta_estado(srv, nombre):
    return os.path.join(srv, 'cerebros', nombre, 'ultimo')


def leer_meta(carpeta):
    ruta = os.path.join(carpeta, 'meta.txt')
    if not os.path.exists(ruta):
        return {}
    with open(ruta, encoding='utf-8') as f:
        return dict(linea.strip().split('=', 1) for linea in f if '=' in linea)


def con_red(b):
    """Si el bot lleva una red (cerebro.interfaz) y no otro programa, como el maestro del entrenamiento."""
    return (b.get('programa') or 'cerebro.interfaz') == 'cerebro.interfaz'


def buscar_bot(cfg, nombre):
    for b in cfg['bots']:
        if b.get('nombre', '').lower() == nombre.lower():
            return b
    return None


def puerto_libre(cfg):
    usados = {int(b.get('puerto', 0)) for b in cfg['bots']}
    p = 8771
    while p in usados:
        p += 1
    return p


def color_libre(cfg):
    """El primer color de camiseta que no lleva ningún bot."""
    usados = {int(b.get('color', 0)) for b in cfg['bots']}
    c = 0
    while c in usados:
        c += 1
    return c


# ======================================================================== el código y su firma

def huella_codigo(carpeta):
    """Huella de los .py del paquete cerebro (con los finales de línea normalizados)."""
    h = hashlib.sha1()
    for dirpath, dirnames, archivos in os.walk(carpeta):
        dirnames[:] = sorted(d for d in dirnames if d != '__pycache__')
        for nombre in sorted(archivos):
            if nombre.endswith('.py'):
                ruta = os.path.join(dirpath, nombre)
                h.update(os.path.relpath(ruta, carpeta).replace(os.sep, '/').encode('utf-8') + b'\0')
                with open(ruta, 'rb') as f:
                    h.update(f.read().replace(b'\r\n', b'\n') + b'\0')
    return h.hexdigest()


_FIRMA = ('import sys\n'
          'from cerebro.red import Red\n'
          'from cerebro.genoma import construir_genoma\n'
          'try:\n'
          '    G = construir_genoma(aprende=sys.argv[3] == "1")\n'
          'except TypeError:\n'                       # un código anterior a genoma/aprendizaje.py: un solo genoma
          '    G = construir_genoma()\n'
          'print(Red(escala=float(sys.argv[1]), semilla=int(sys.argv[2]), hilos=1, verbose=False, genoma=G).firma())\n')
_firmas = {}


def firma_del_codigo(raiz, escala, semilla, de=None):
    """La firma que daría el código de `raiz` a un cerebro de esa escala y esa semilla.  Un estado
    guardado solo se carga si su firma es la misma (Red.cargar).  El código lleva dos genomas: el que aprende
    (cerebro/genoma/aprendizaje.py) y el anterior, con el que siguen los cerebros guardados antes.  Con `de`
    (la firma de un cerebro guardado) devuelve la del genoma anterior si es la suya."""
    f = _firma_variante(raiz, escala, semilla, True)
    if de is not None and f != de:
        g = _firma_variante(raiz, escala, semilla, False)
        if g == de:
            return g
    return f


def _firma_variante(raiz, escala, semilla, aprende):
    clave = (os.path.normcase(raiz), float(escala), int(semilla), bool(aprende))
    if clave not in _firmas:
        if not os.path.isdir(os.path.join(raiz, 'cerebro')):
            raise Error(f'no hay código del cerebro en {raiz}')
        env = dict(os.environ, PYTHONIOENCODING='utf-8', NUMBA_NUM_THREADS='1')
        r = subprocess.run([sys.executable, '-c', _FIRMA, repr(float(escala)), str(int(semilla)), '1' if aprende else '0'], cwd=raiz,
                           capture_output=True, text=True, encoding='utf-8', errors='replace', env=env, timeout=1800)
        if r.returncode != 0 or not r.stdout.strip():
            raise Error(f'no se pudo calcular la firma con el código de {raiz}:\n{r.stderr.strip()[-2000:]}')
        _firmas[clave] = r.stdout.strip().splitlines()[-1]
    return _firmas[clave]


def info_git(raiz):
    """Commit y rama del repositorio, si raiz es su raíz; None si no (por ejemplo, el código de una versión)."""
    def git(*args):
        try:
            r = subprocess.run(['git', '-C', raiz, *args], capture_output=True, text=True, encoding='utf-8',
                               errors='replace')
        except OSError:
            return None
        return r.stdout.strip() if r.returncode == 0 else None
    arriba = git('rev-parse', '--show-toplevel')
    if not arriba or os.path.normcase(os.path.normpath(arriba)) != os.path.normcase(os.path.normpath(raiz)):
        return None
    cambios = git('status', '--porcelain', '--', 'cerebro', 'minecraft-server/mod')
    return dict(commit=git('rev-parse', 'HEAD'), rama=git('rev-parse', '--abbrev-ref', 'HEAD'),
                cambios_sin_confirmar=bool(cambios))


def sha1_archivo(ruta):
    h = hashlib.sha1()
    with open(ruta, 'rb') as f:
        for trozo in iter(lambda: f.read(1 << 20), b''):
            h.update(trozo)
    return h.hexdigest()


# ======================================================================== copiar un cerebro

def foto(carpeta):
    out = {}
    for nombre in os.listdir(carpeta):
        st = os.stat(os.path.join(carpeta, nombre))
        out[nombre] = (st.st_mtime_ns, st.st_size)
    return out


def sin_terminar(carpeta, nombres):
    """Para copytree: un guardado que no llegó a terminarse (cerebro/guardado.py) no se copia.  Si llegó a
    terminarse y se cortó al pasar los archivos a su sitio, sí: quien cargue la copia lo completa."""
    p = '.guardando'
    return [p] if p in nombres and not os.path.exists(os.path.join(carpeta, p, 'listo.json')) else []


def copiar_estado(origen, destino, quieto_s=5.0, intentos=8):
    """Copia un estado guardado entero.  Los archivos de un cerebro que se guarda pasan a su sitio uno a uno, así que
    si alguno es de hace menos de quieto_s segundos espera, y si algo cambia mientras copia, vuelve a copiar."""
    for _ in range(intentos):
        antes = foto(origen)
        hace = time.time() - max(m for m, _ in antes.values()) / 1e9
        if hace < quieto_s:
            time.sleep(quieto_s - hace + 0.5)
            continue
        if os.path.exists(destino):
            shutil.rmtree(destino)
        shutil.copytree(origen, destino, ignore=sin_terminar)
        if foto(origen) == antes:
            return
    raise Error(f'{origen} no ha dejado de cambiar mientras se copiaba; vuelve a intentarlo')


# ======================================================================== las fichas

def carpeta_version(srv, nombre):
    if not NOMBRE_VERSION.fullmatch(nombre or ''):
        raise Error('nombre de versión no válido: letras, cifras, _, - y . (hasta 64), sin espacios')
    return os.path.join(srv, 'versiones', nombre)


def leer_version(srv, nombre):
    ruta = os.path.join(carpeta_version(srv, nombre), 'version.json')
    if not os.path.exists(ruta):
        raise Error(f'no hay ninguna versión {nombre} (python versiones.py lista)')
    with open(ruta, encoding='utf-8') as f:
        return json.load(f)


def num(x, dec=0):
    """Un número a la española: 23.372,9."""
    return f'{x:,.{dec}f}'.replace(',', ' ').replace('.', ',').replace(' ', '.')


def segundos_por_dia(ficha):
    return 24000 * float(ficha['mundo'].get('dtMs') or 50) / 1000.0


def y_lista(nombres):
    nombres = list(nombres)
    return nombres[0] if len(nombres) == 1 else ', '.join(nombres[:-1]) + ' y ' + nombres[-1]


def leeme(ficha):
    v = ficha['version']
    fecha = datetime.datetime.fromisoformat(ficha['fecha'])
    dia = segundos_por_dia(ficha)
    bots = list(ficha['cerebros'])
    L = [f'# Versión {v}', '', f'Guardada el {fecha:%d/%m/%Y} a las {fecha:%H:%M}.'
         + (f' {ficha["nota"]}' if ficha.get('nota') else ''), '',
         '| Carpeta | Qué es |', '|---|---|',
         '| `codigo/cerebro/` | El código del cerebro tal como estaba: el genoma, la red, el núcleo, el simulador y la '
         'interfaz. |',
         f'| `mod/` | El mod de Minecraft con el que vivieron: {", ".join(m["archivo"] for m in ficha["mod"]) or "no se encontró"}. |']
    for n in bots:
        L.append(f'| `cerebros/{n}/` | El cerebro entero de {n} (sinapsis, química y lo aprendido) y su cuerpo '
                 '(hambre, temperatura, heridas). |')
    L += ['', '## Los cerebros', '',
          '| Bot | Escala | Semilla | Neuronas | Tiempo de cerebro | Días del mundo | Plasticidad | Guardado | Firma |',
          '|---|---:|---:|---:|---:|---:|---:|---|---|']
    for n in bots:
        c = ficha['cerebros'][n]
        plast = '–' if c.get('plasticidad') is None else f'{c["plasticidad"]:g}'
        L.append(f'| {n} | {c["escala"]:g} | {c["semilla"]} | {num(c["N"])} | {num(c["t_s"])} s | '
                 f'{num(c["t_s"] / dia, 1)} | {plast} | {c["guardado"].replace("T", " ")} | `{c["firma"][:10]}` |')
    L += ['', f'El tiempo de cerebro cuenta desde que empezó su desarrollo; un día del mundo son {num(dia)} s de cerebro. '
          'La firma resume el genoma, la escala y la semilla: un cerebro guardado solo se carga con un código que le dé '
          'la misma.', '']
    g = ficha['codigo'].get('git')
    if g:
        L.append(f'- **Código:** commit `{g["commit"][:7]}` de la rama `{g["rama"]}`'
                 + (', con cambios sin confirmar: la copia de `codigo/` es la que vale.' if g['cambios_sin_confirmar']
                    else '.'))
    else:
        L.append(f'- **Código:** el de `{ficha["codigo"].get("origen", "?")}`, no el del repositorio.')
    m = ficha['mundo']
    L.append(f'- **Mundo:** un tic de {m.get("dtMs")} ms, compresión {m.get("compresion"):g}, cuidador '
             f'{"encendido" if m.get("cuidar") else "apagado"}, Madre {"encendida" if m.get("madre", True) else "apagada"}.')

    def orden(o, nota):
        return f'{o:<56}# {nota}'
    L += ['', '## Montarla', '', 'Con el servidor parado, desde `minecraft-server/`:', '', '```powershell',
          orden(f'python versiones.py montar {v}', f'{y_lista(bots)}, con sus nombres' if len(bots) > 1 else bots[0]),
          orden(f'python versiones.py montar {v} {bots[0]} --como OTRO', f'una copia de {bots[0]} con otro nombre'),
          '```', '',
          '`montar` comprueba antes que el código con que arrancan los cerebros puede cargarlos. Si el genoma ha '
          'cambiado desde entonces, lo dice, y entonces:', '', '```powershell',
          orden(f'python versiones.py codigo {v}', 'los cerebros arrancan con el código de esta versión'),
          orden('python versiones.py codigo', 'vuelven a arrancar con el del repositorio'), '```', '',
          'Más en `docs/MINECRAFT.md`, «Elegir y montar un cerebro».', '']
    return '\n'.join(L)


# ======================================================================== las órdenes

def guardar(srv, nombre, bots, nota):
    cfg = leer_config(srv)
    carpeta = carpeta_version(srv, nombre)
    if os.path.exists(carpeta):
        raise Error(f'ya hay una versión {nombre}: elige otro nombre')
    raiz = raiz_codigo(srv, cfg)
    if not os.path.isdir(os.path.join(raiz, 'cerebro')):
        raise Error(f'no hay código del cerebro en {raiz}')
    nombres = bots or [b['nombre'] for b in cfg['bots'] if con_red(b)]
    if not nombres:
        raise Error('no hay bots con red en config/cerebro.json; di cuáles con --bots')
    fuentes = {}
    for n in nombres:
        b = buscar_bot(cfg, n)
        real = b['nombre'] if b else n
        origen = carpeta_estado(srv, real)
        if not leer_meta(origen):
            raise Error(f'{real} no tiene un cerebro guardado en {origen}')
        fuentes[real] = (origen, b)

    os.makedirs(os.path.dirname(carpeta), exist_ok=True)
    tmp = carpeta + '.a_medias'
    if os.path.exists(tmp):
        shutil.rmtree(tmp)
    try:
        print(f'código {de(srv, raiz)}...', flush=True)
        shutil.copytree(os.path.join(raiz, 'cerebro'), os.path.join(tmp, 'codigo', 'cerebro'), ignore=IGNORAR_CODIGO)
        os.makedirs(os.path.join(tmp, 'mod'))
        mods = []
        for jar in sorted(glob.glob(os.path.join(srv, 'mods', 'cerebro-minecraft*.jar'))):
            shutil.copy2(jar, os.path.join(tmp, 'mod'))
            mods.append(dict(archivo=os.path.basename(jar), sha1=sha1_archivo(jar)))
        fichas = {}
        for n, (origen, b) in fuentes.items():
            print(f'cerebro de {n}...', flush=True)
            destino = os.path.join(tmp, 'cerebros', n)
            copiar_estado(origen, destino)
            meta = leer_meta(destino)
            with open(os.path.join(destino, 'cerebro.json'), encoding='utf-8') as f:
                cj = json.load(f)
            hora = datetime.datetime.fromtimestamp(os.path.getmtime(os.path.join(destino, 'cerebro.json')))
            fichas[n] = dict(escala=float(meta['escala']), semilla=int(meta['semilla']), N=int(meta['N']),
                             firma=meta['firma'], t_s=cj['t'] / 1000.0, fase=cj.get('fase'),
                             plasticidad=cj.get('plast'), guardado=hora.isoformat(timespec='seconds'),
                             ajustes={k: b[k] for k in AJUSTES_BOT if b and b.get(k) is not None})
        ficha = dict(version=nombre, fecha=datetime.datetime.now().isoformat(timespec='seconds'), nota=nota or '',
                     codigo=dict(huella=huella_codigo(os.path.join(tmp, 'codigo', 'cerebro')),
                                 origen=rel(srv, raiz), git=info_git(raiz)),
                     mod=mods, mundo={k: cfg.get(k, True if k == 'madre' else None) for k in AJUSTES_MUNDO},
                     cerebros=fichas)
        with open(os.path.join(tmp, 'version.json'), 'w', encoding='utf-8', newline='\n') as f:
            json.dump(ficha, f, ensure_ascii=False, indent=1)
        with open(os.path.join(tmp, 'LEEME.md'), 'w', encoding='utf-8', newline='\n') as f:
            f.write(leeme(ficha))
        os.replace(tmp, carpeta)
    except BaseException:
        shutil.rmtree(tmp, ignore_errors=True)
        raise
    dia = segundos_por_dia(ficha)
    print(f'versión {nombre} guardada en {rel(srv, carpeta)}:')
    for n, c in fichas.items():
        print(f'  {n}: escala {c["escala"]:g}, semilla {c["semilla"]}, t = {num(c["t_s"])} s '
              f'({num(c["t_s"] / dia, 1)} días del mundo), guardado a las {c["guardado"][11:]}')


def lista(srv):
    cfg = leer_config(srv)
    raiz = raiz_codigo(srv, cfg)
    print(f'Los cerebros arrancan con el código {de(srv, raiz)} (raiz en config/cerebro.json).')
    base = os.path.join(srv, 'versiones')
    nombres = sorted(d for d in os.listdir(base) if os.path.exists(os.path.join(base, d, 'version.json'))) \
        if os.path.isdir(base) else []
    if not nombres:
        print('No hay versiones guardadas: python versiones.py guardar NOMBRE')
        return
    huella = huella_codigo(os.path.join(raiz, 'cerebro')) if os.path.isdir(os.path.join(raiz, 'cerebro')) else None
    for v in nombres:
        ficha = leer_version(srv, v)
        dia = segundos_por_dia(ficha)
        fecha = datetime.datetime.fromisoformat(ficha['fecha'])
        print(f'\n{v}  (guardada el {fecha:%d/%m/%Y} a las {fecha:%H:%M})' + (f'  {ficha["nota"]}' if ficha.get('nota') else ''))
        for n, c in ficha['cerebros'].items():
            print(f'  {n:<16} escala {c["escala"]:g}, semilla {c["semilla"]}, {num(c["t_s"] / dia, 1)} días del mundo')
        if huella == ficha['codigo']['huella']:
            print('  el mismo código que el de ahora: se monta tal cual')
            continue
        ok = all(firma_del_codigo(raiz, c['escala'], c['semilla'], c['firma']) == c['firma'] for c in ficha['cerebros'].values())
        if ok:
            print('  otro código, mismo genoma: se carga, pero vive con las reglas del código de ahora '
                  f'(para que viva como entonces: python versiones.py codigo {v})')
        else:
            print(f'  otro genoma: para montarla, antes python versiones.py codigo {v}')


def montar(srv, version, bots, como):
    cfg = leer_config(srv)
    exigir_parado(srv)
    ficha = leer_version(srv, version)
    carpeta = carpeta_version(srv, version)
    tiene = {n.lower(): n for n in ficha['cerebros']}
    elegidos = []
    for n in bots or list(ficha['cerebros']):
        real = tiene.get(n.lower())
        if real is None:
            raise Error(f'la versión {version} no tiene a {n} (tiene a {y_lista(ficha["cerebros"])})')
        if real not in elegidos:
            elegidos.append(real)
    if como is not None:
        if len(elegidos) != 1:
            raise Error('--como solo vale para montar un bot')
        if not NOMBRE_BOT.fullmatch(como):
            raise Error('el nombre tiene que tener de 3 a 16 letras, cifras o _ (como el de un jugador)')
    raiz = raiz_codigo(srv, cfg)
    for n in elegidos:
        c = ficha['cerebros'][n]
        print(f'comprobando que el código {de(srv, raiz)} puede cargar a {n}...', flush=True)
        f = firma_del_codigo(raiz, c['escala'], c['semilla'], c['firma'])
        if f != c['firma']:
            raise Error(f'el código {de(srv, raiz)} es de otro genoma que el cerebro de {n} (firma {f[:10]} '
                        f'frente a {c["firma"][:10]}): no lo podría cargar.\nPara que los cerebros arranquen con el '
                        f'código de la versión: python versiones.py codigo {version}')
    marca = datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
    for n in elegidos:
        destino = como or n
        c = ficha['cerebros'][n]
        aj = c.get('ajustes') or {}
        b = buscar_bot(cfg, destino)
        if b is not None:
            destino = b['nombre']
        ultimo = carpeta_estado(srv, destino)
        if os.path.exists(ultimo):
            anterior = os.path.join(os.path.dirname(ultimo), f'anterior_{marca}')
            os.rename(ultimo, anterior)
            print(f'  el cerebro que tenía {destino} queda en {rel(srv, anterior)}')
        shutil.copytree(os.path.join(carpeta, 'cerebros', n), ultimo)
        if b is None:
            b = dict(nombre=destino, escala=c['escala'], semilla=c['semilla'], host='127.0.0.1',
                     puerto=puerto_libre(cfg), hilos=aj.get('hilos', 2), lanzar=True,
                     deglucion=aj.get('deglucion', 'refleja'), color=color_libre(cfg),
                     dispositivo=aj.get('dispositivo', 'cpu'))
            cfg['bots'].append(b)
            nuevo = True
        else:
            b['escala'], b['semilla'] = c['escala'], c['semilla']
            if aj.get('deglucion'):
                b['deglucion'] = aj['deglucion']
            nuevo = False
        if aj.get('plasticidad') is not None:
            b['plasticidad'] = aj['plasticidad']
        else:
            b.pop('plasticidad', None)
        print(f'  {destino}: el cerebro de {n} de la versión {version} ({num(c["t_s"] / segundos_por_dia(ficha), 1)} '
              f'días del mundo), puerto {b["puerto"]}' + (' (bot nuevo en la configuración)' if nuevo else ''))
    escribir_config(srv, cfg)
    for k in ('dtMs', 'compresion'):
        if ficha['mundo'].get(k) is not None and cfg.get(k) != ficha['mundo'][k]:
            print(f'  ojo: la versión vivió con {k} = {ficha["mundo"][k]} y config/cerebro.json tiene {cfg.get(k)}')
    print('Listo: al arrancar el servidor (.\\start.ps1) cada bot vuelve donde estaba, o al punto de aparición del '
          'mundo si es nuevo en él (/cerebro traer NOMBRE para traerlo).')


def codigo(srv, version, forzar):
    cfg = leer_config(srv)
    exigir_parado(srv)
    if version:
        leer_version(srv, version)
        nueva, ruta = f'versiones/{version}/codigo', os.path.join(carpeta_version(srv, version), 'codigo')
    else:
        nueva, ruta = '..', os.path.normpath(os.path.join(srv, '..'))
    if not os.path.isdir(os.path.join(ruta, 'cerebro')):
        raise Error(f'no hay código del cerebro en {ruta}')
    malos = []
    for b in cfg['bots']:
        meta = leer_meta(carpeta_estado(srv, b['nombre']))
        if meta:
            print(f'comprobando que ese código puede cargar a {b["nombre"]}...', flush=True)
            if firma_del_codigo(ruta, meta['escala'], meta['semilla'], meta['firma']) != meta['firma']:
                malos.append(b['nombre'])
    if malos and not forzar:
        raise Error(f'con ese código no se podrían cargar los cerebros de {y_lista(malos)}: son de otro genoma. '
                    'Sácalos antes del mundo (/cerebro quitar NOMBRE) o monta otros (o usa --forzar)')
    cfg['raiz'] = nueva
    escribir_config(srv, cfg)
    print(f'Los cerebros arrancarán con el código {de(srv, ruta)}.'
          + (f' No podrán cargar a {y_lista(malos)}.' if malos else ''))


def nombre_valido(nombre):
    if not NOMBRE_BOT.fullmatch(nombre or ''):
        raise Error('el nombre tiene que tener de 3 a 16 letras, cifras o _ (como el de un jugador)')


def plantilla(srv, cfg, escala, semilla):
    """El cerebro recién desarrollado de esa escala y semilla con que nace un bot nuevo (ver cerebro/interfaz)."""
    sufijo = '' if int(semilla) == 1 else f'_s{int(semilla)}'
    return os.path.join(raiz_codigo(srv, cfg), 'resultados', f'estado_adulto_{float(escala):g}{sufijo}')


def apartar(srv, nombre):
    """Si el nombre ya tenía un cerebro guardado, lo deja en cerebros/NOMBRE/anterior_FECHA."""
    ultimo = carpeta_estado(srv, nombre)
    if os.path.exists(ultimo):
        anterior = os.path.join(os.path.dirname(ultimo), 'anterior_' + datetime.datetime.now().strftime('%Y%m%d-%H%M%S'))
        os.rename(ultimo, anterior)
        print(f'  el cerebro que había guardado como {nombre} queda en {rel(srv, anterior)}')


def bot_nuevo(cfg, nombre, escala, semilla, hilos=2, deglucion='refleja', plasticidad=None, dispositivo='cpu'):
    b = dict(nombre=nombre, escala=float(escala), semilla=int(semilla), host='127.0.0.1', puerto=puerto_libre(cfg),
             hilos=int(hilos), lanzar=True, deglucion=deglucion, color=color_libre(cfg),
             dispositivo=dispositivo_valido(dispositivo))
    if plasticidad is not None:
        b['plasticidad'] = float(plasticidad)
    cfg['bots'].append(b)
    return b


def dispositivo_valido(d):
    d = (d or 'cpu').lower()
    if d not in ('cpu', 'gpu'):
        raise Error(f'el dispositivo es cpu o gpu, no {d}')
    return d


def nuevo(srv, nombre, escala, semilla, plasticidad, deglucion, hilos, dispositivo='cpu'):
    cfg = leer_config(srv)
    exigir_parado(srv)
    nombre_valido(nombre)
    if buscar_bot(cfg, nombre):
        raise Error(f'ya hay un bot {buscar_bot(cfg, nombre)["nombre"]} en config/cerebro.json')
    if escala <= 0 or escala > 1:
        raise Error('la escala es la fracción de la red de 8 millones: entre 0 y 1')
    if semilla < 1:
        raise Error('la semilla es un número entero desde 1')
    if plasticidad is not None and plasticidad < 0:
        raise Error('la plasticidad no puede ser negativa')
    apartar(srv, nombre)
    b = bot_nuevo(cfg, nombre, escala, semilla, hilos, deglucion, plasticidad, dispositivo)
    escribir_config(srv, cfg)
    base = plantilla(srv, cfg, escala, semilla)
    meta = leer_meta(base)
    print(f'{nombre}: bot nuevo, escala {escala:g}, semilla {semilla}, puerto {b["puerto"]}, en la {b["dispositivo"].upper()}'
          + (f', plasticidad ×{plasticidad:g}' if plasticidad is not None else ''))
    if meta:
        print(f'  nacerá con el cerebro recién desarrollado de {rel(srv, base)} ({int(meta["N"]):,} neuronas)'.replace(',', '.'))
    else:
        print(f'  ojo: no hay {rel(srv, base)}: el cerebro se desarrollará la primera vez que arranque (a escala 0,02 '
              'tarda menos de un minuto; a escala 1, un cuarto de hora) y se guardará ahí para los siguientes')
    print('Al arrancar el servidor aparece en el punto de aparición del mundo (/cerebro traer NOMBRE para traerlo).')


def clonar(srv, origen, nombre):
    cfg = leer_config(srv)
    exigir_parado(srv)
    nombre_valido(nombre)
    b0 = buscar_bot(cfg, origen)
    real = b0['nombre'] if b0 else origen
    fuente = carpeta_estado(srv, real)
    meta = leer_meta(fuente)
    if not meta:
        raise Error(f'{real} no tiene un cerebro guardado en {rel(srv, fuente)}')
    if buscar_bot(cfg, nombre):
        raise Error(f'ya hay un bot {buscar_bot(cfg, nombre)["nombre"]} en config/cerebro.json')
    if nombre.lower() == real.lower():
        raise Error(f'para volver a poner a {real} con su cerebro: python versiones.py volver {real}')
    apartar(srv, nombre)
    print(f'copiando el cerebro de {real}...', flush=True)
    shutil.copytree(fuente, carpeta_estado(srv, nombre), ignore=sin_terminar)
    b0 = b0 or {}
    b = bot_nuevo(cfg, nombre, meta['escala'], meta['semilla'], b0.get('hilos', 2), b0.get('deglucion', 'refleja'),
                  b0.get('plasticidad'), b0.get('dispositivo', 'cpu'))
    escribir_config(srv, cfg)
    with open(os.path.join(fuente, 'cerebro.json'), encoding='utf-8') as f:
        t_s = json.load(f)['t'] / 1000.0
    dia = segundos_por_dia(dict(mundo=cfg))
    print(f'{nombre}: bot nuevo con una copia del cerebro de {real} ({num(t_s / dia, 1)} días del mundo), '
          f'puerto {b["puerto"]}. Desde ahora cada uno aprende por su cuenta.')
    print('Al arrancar el servidor aparece en el punto de aparición del mundo (/cerebro traer NOMBRE para traerlo).')


def adaptar(srv, bots):
    """Pasa el cerebro guardado de cada bot al genoma del código con que arrancan los cerebros, si la estructura
    de la red es la misma (cerebro/adaptar.py).  El que tenía queda en cerebros/NOMBRE/anterior_FECHA."""
    cfg = leer_config(srv)
    exigir_parado(srv)
    raiz = raiz_codigo(srv, cfg)
    if not bots:
        bots = [b['nombre'] for b in cfg['bots'] if con_red(b)]
    marca = datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
    for nombre in bots:
        b = buscar_bot(cfg, nombre)
        real = b['nombre'] if b else nombre
        ultimo = carpeta_estado(srv, real)
        meta = leer_meta(ultimo)
        if not meta:
            raise Error(f'{real} no tiene un cerebro guardado en {rel(srv, ultimo)}')
        f = firma_del_codigo(raiz, meta['escala'], meta['semilla'], meta['firma'])
        if f == meta.get('firma'):
            print(f'{real}: su cerebro ya es del genoma del código {de(srv, raiz)}; no hace falta adaptarlo')
            continue
        nuevo = os.path.join(os.path.dirname(ultimo), f'adaptado_{marca}')
        print(f'{real}: adaptando su cerebro (firma {meta.get("firma", "?")[:10]}) al genoma del código {de(srv, raiz)} '
              f'(firma {f[:10]})...', flush=True)
        env = dict(os.environ, PYTHONIOENCODING='utf-8')
        r = subprocess.run([sys.executable, '-m', 'cerebro.adaptar', ultimo, nuevo], cwd=raiz, capture_output=True,
                           text=True, encoding='utf-8', errors='replace', env=env, timeout=3600)
        if r.returncode != 0:
            shutil.rmtree(nuevo, ignore_errors=True)
            raise Error(f'no se pudo adaptar el cerebro de {real}:\n{(r.stderr or r.stdout).strip()[-2000:]}')
        print('\n'.join('  ' + linea for linea in r.stdout.strip().splitlines() if not linea.startswith('adaptado:')))
        anterior = os.path.join(os.path.dirname(ultimo), f'anterior_{marca}')
        os.rename(ultimo, anterior)
        os.rename(nuevo, ultimo)
        print(f'  el cerebro que tenía {real} queda en {rel(srv, anterior)}')
    print('Listo: al arrancar el servidor cada bot sigue con su cerebro, ya con el genoma nuevo.')


def quitar(srv, nombre):
    cfg = leer_config(srv)
    exigir_parado(srv)
    b = buscar_bot(cfg, nombre)
    if b is None:
        raise Error(f'no hay ningún bot {nombre} en config/cerebro.json')
    cfg['bots'].remove(b)
    escribir_config(srv, cfg)
    carpeta = os.path.dirname(carpeta_estado(srv, b['nombre']))
    if os.path.isdir(carpeta):                       # sus ajustes, para cuando vuelva
        with open(os.path.join(carpeta, 'bot.json'), 'w', encoding='utf-8', newline='\n') as f:
            json.dump(b, f, ensure_ascii=False, indent=2)
    print(f'{b["nombre"]} ya no está en config/cerebro.json: no vuelve al arrancar el servidor. Su cerebro sigue en '
          f'{rel(srv, os.path.dirname(carpeta_estado(srv, b["nombre"])))} (python versiones.py volver {b["nombre"]}).')


def volver(srv, nombre):
    cfg = leer_config(srv)
    exigir_parado(srv)
    nombre_valido(nombre)
    if buscar_bot(cfg, nombre):
        raise Error(f'{buscar_bot(cfg, nombre)["nombre"]} ya está en config/cerebro.json')
    reales = [d for d in os.listdir(os.path.join(srv, 'cerebros'))] if os.path.isdir(os.path.join(srv, 'cerebros')) else []
    real = next((d for d in reales if d.lower() == nombre.lower()), nombre)
    meta = leer_meta(carpeta_estado(srv, real))
    if not meta:
        raise Error(f'{real} no tiene un cerebro guardado en {rel(srv, carpeta_estado(srv, real))}')
    antes = {}
    ruta = os.path.join(srv, 'cerebros', real, 'bot.json')
    if os.path.exists(ruta):                         # los ajustes que tenía al quitarlo
        with open(ruta, encoding='utf-8') as f:
            antes = json.load(f)
    b = bot_nuevo(cfg, real, meta['escala'], meta['semilla'], antes.get('hilos', 2), antes.get('deglucion', 'refleja'),
                  antes.get('plasticidad'), antes.get('dispositivo', 'cpu'))
    if antes.get('puerto') and all(int(o.get('puerto', 0)) != int(antes['puerto']) for o in cfg['bots'] if o is not b):
        b['puerto'] = int(antes['puerto'])
    if antes.get('color') is not None and all(int(o.get('color', 0)) != int(antes['color']) for o in cfg['bots'] if o is not b):
        b['color'] = int(antes['color'])
    escribir_config(srv, cfg)
    print(f'{real} vuelve con su cerebro (escala {float(meta["escala"]):g}, semilla {meta["semilla"]}), puerto {b["puerto"]}.')


def main(argv=None):
    try:
        sys.stdout.reconfigure(encoding='utf-8')
        sys.stderr.reconfigure(encoding='utf-8')
    except Exception:
        pass
    p = argparse.ArgumentParser(prog='python versiones.py', description='Versiones de los cerebros de los bots.')
    p.add_argument('--servidor', default=AQUI, help='carpeta del servidor (por omisión, la de este archivo)')
    sub = p.add_subparsers(dest='orden', required=True)
    sub.add_parser('lista', help='las versiones guardadas')
    g = sub.add_parser('guardar', help='guarda el código y los cerebros de los bots como una versión')
    g.add_argument('nombre')
    g.add_argument('--bots', nargs='+')
    g.add_argument('--nota', default='')
    m = sub.add_parser('montar', help='pone cerebros de una versión en el servidor (parado)')
    m.add_argument('version')
    m.add_argument('bots', nargs='*')
    m.add_argument('--como')
    c = sub.add_parser('codigo', help='con qué código arrancan los cerebros (servidor parado)')
    c.add_argument('version', nargs='?')
    c.add_argument('--forzar', action='store_true')
    n = sub.add_parser('nuevo', help='un bot nuevo con un cerebro recién desarrollado (servidor parado)')
    n.add_argument('nombre')
    n.add_argument('--escala', type=float, default=0.02)
    n.add_argument('--semilla', type=int, default=1)
    n.add_argument('--plasticidad', type=float)
    n.add_argument('--deglucion', default='refleja', choices=('refleja', 'voluntaria'))
    n.add_argument('--hilos', type=int, default=2)
    n.add_argument('--dispositivo', default='cpu', type=str.lower, choices=('cpu', 'gpu'))
    k = sub.add_parser('clonar', help='un bot nuevo con una copia del cerebro guardado de otro (servidor parado)')
    k.add_argument('origen')
    k.add_argument('nombre')
    q = sub.add_parser('quitar', help='saca un bot de la configuración; su cerebro se queda guardado (servidor parado)')
    q.add_argument('nombre')
    v = sub.add_parser('volver', help='vuelve a poner un bot quitado, con su cerebro (servidor parado)')
    v.add_argument('nombre')
    d = sub.add_parser('adaptar', help='pasa el cerebro de los bots a un genoma nuevo con la misma estructura '
                                       '(servidor parado)')
    d.add_argument('bots', nargs='*')
    a = p.parse_args(argv)
    srv = os.path.abspath(a.servidor)
    try:
        if a.orden == 'lista':
            lista(srv)
        elif a.orden == 'guardar':
            guardar(srv, a.nombre, a.bots, a.nota)
        elif a.orden == 'montar':
            montar(srv, a.version, a.bots, a.como)
        elif a.orden == 'codigo':
            codigo(srv, a.version, a.forzar)
        elif a.orden == 'nuevo':
            nuevo(srv, a.nombre, a.escala, a.semilla, a.plasticidad, a.deglucion, a.hilos, a.dispositivo)
        elif a.orden == 'clonar':
            clonar(srv, a.origen, a.nombre)
        elif a.orden == 'quitar':
            quitar(srv, a.nombre)
        elif a.orden == 'adaptar':
            adaptar(srv, a.bots)
        else:
            volver(srv, a.nombre)
    except Error as e:
        print(f'error: {e}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
