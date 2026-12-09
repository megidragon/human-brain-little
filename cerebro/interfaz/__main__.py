# -*- coding: utf-8 -*-
"""
Arranca el cerebro como servidor para que un mundo externo se conecte.

    python -m cerebro.interfaz [--escala 0.05] [--puerto 8765] [--dt 20]

Opciones:
    --escala E         fracción de la red de 8 millones (0.05 simula más o menos en tiempo real).
                       Con --estado, por omisión la del estado guardado
    --semilla S        individuo: el mismo genoma cableado con otro azar (1).  Con --estado, por
                       omisión la del estado guardado
    --estado CARPETA   cerebro adulto que cargar (por omisión resultados/estado_adulto_E, o
                       resultados/estado_adulto_E_sS si la semilla no es 1; si no existe se
                       desarrolla y se guarda ahí)
    --puerto P         puerto TCP (8765);  --host H: dirección de escucha (127.0.0.1)
    --dt MS            duración por omisión de un tic, múltiplo de 10 (20)
    --sin-fisiologia   sin medio interno (hambre, sed, temperatura, cansancio, enfermedad)
    --compresion K     segundos del cuerpo por segundo simulado para lo lento (60)
    --deglucion M      'refleja' (lo que entra en la boca se traga solo) o 'voluntaria' (lo traga la red)
    --homeostasis F    ritmo de la homeostasis de la red como múltiplo del del adulto (0.1 = diez veces
                       más lenta: las señales sostenidas del cuerpo tardan minutos, no segundos, en
                       dejar de notarse).  Sin la opción se conserva el que tenga el estado cargado
    --tiempo-real      no ir más deprisa que el reloj de pared
    --guardar-en C     carpeta donde el mundo puede pedir que se guarde el estado
    --guardar-cada S   además, guardar ahí cada S segundos simulados
    --congelado        sin plasticidad ni homeostasis (para pruebas repetibles; no aprende)
    --hilos N          hilos de cálculo
"""
import argparse
import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def leer_meta(carpeta):
    """Escala, semilla y firma de un estado guardado ({} si la carpeta no tiene uno)."""
    ruta = os.path.join(carpeta or '', 'meta.txt')
    if not carpeta or not os.path.exists(ruta):
        return {}
    with open(ruta, encoding='utf-8') as f:
        return dict(linea.strip().split('=', 1) for linea in f if '=' in linea)


def carpeta_adulto(escala, semilla=1):
    """Dónde se guarda el cerebro adulto de una escala y una semilla."""
    sufijo = '' if int(semilla) == 1 else f'_s{int(semilla)}'
    return os.path.join(RAIZ, 'resultados', f'estado_adulto_{escala:g}{sufijo}')


def cerebro_adulto(escala=None, carpeta=None, hilos=None, verbose=True, homeostasis=None, semilla=None):
    """Carga el cerebro adulto de esa escala y esa semilla; si no existe lo desarrolla y lo guarda.
    Con `carpeta` y sin escala o semilla, se toman las del estado guardado en ella.
    `homeostasis`: ritmo de la homeostasis como múltiplo del del adulto (parámetro de ejecución, no del
    genoma).  El factor se guarda con el estado, así que repetirlo al reanudar una sesión no lo acumula;
    None conserva el que tenga el estado."""
    from .. import Cerebro
    meta = leer_meta(carpeta)
    escala = float(escala if escala is not None else meta.get('escala', 0.05))
    semilla = int(semilla if semilla is not None else meta.get('semilla', 1))
    carpeta = carpeta or carpeta_adulto(escala, semilla)
    c = Cerebro(escala=escala, semilla=semilla, hilos=hilos, verbose=False)
    if os.path.exists(os.path.join(carpeta, 'cerebro.json')):
        c.cargar(carpeta)
        if verbose:
            print(f'cerebro adulto de {c.red.N:,} neuronas cargado de {carpeta}', flush=True)
    else:
        if verbose:
            print(f'no hay cerebro adulto en {carpeta}: se desarrolla uno (escala {escala:g}, semilla {semilla}; '
                  f'30 s simulados)...', flush=True)
        c.desarrollar(30.0)
        c.madurar()
        os.makedirs(carpeta, exist_ok=True)
        c.guardar(carpeta)
    if homeostasis is not None:
        if homeostasis <= 0:
            raise ValueError('homeostasis tiene que ser mayor que 0 (para detenerla, --congelado)')
        f = float(homeostasis) / float(c.cfg.get('homeostasis_f', 1.0))
        for k in ('eta_e', 'eta_i', 'eta_gr'):
            c.cfg[k] *= f
        c.cfg['homeostasis_f'] = float(homeostasis)
    return c


def main(argv=None):
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass
    p = argparse.ArgumentParser(prog='python -m cerebro.interfaz', description='Servidor del cerebro para mundos externos.')
    p.add_argument('--escala', type=float)
    p.add_argument('--semilla', type=int)
    p.add_argument('--estado')
    p.add_argument('--host', default='127.0.0.1')
    p.add_argument('--puerto', type=int, default=8765)
    p.add_argument('--dt', type=int, default=20)
    p.add_argument('--sin-fisiologia', action='store_true')
    p.add_argument('--compresion', type=float, default=60.0)
    p.add_argument('--deglucion', default='refleja', choices=('refleja', 'voluntaria'))
    p.add_argument('--homeostasis', type=float)
    p.add_argument('--tiempo-real', action='store_true')
    p.add_argument('--guardar-en')
    p.add_argument('--guardar-cada', type=float, default=0.0)
    p.add_argument('--congelado', action='store_true')
    p.add_argument('--hilos', type=int)
    a = p.parse_args(argv)

    from .cuerpo import Cuerpo
    from .protocolo import Servidor
    c = cerebro_adulto(a.escala, a.estado, a.hilos, homeostasis=a.homeostasis, semilla=a.semilla)
    if a.congelado:
        c.congelar(estructura=True, aprendizaje=True, homeostasis=True)
    cuerpo = Cuerpo(c, dt_ms=a.dt, fisiologia=not a.sin_fisiologia, compresion=a.compresion, deglucion=a.deglucion)
    if a.estado and os.path.exists(os.path.join(a.estado, 'cuerpo.json')):
        cuerpo.cargar(a.estado, cerebro=False)           # el cerebro ya está cargado: no pisar las opciones
    m = cuerpo.manifiesto()
    print(f"cuerpo listo: {m['red']['receptoras']} neuronas receptoras, {m['red']['efectoras']} efectoras, "
          f"{len(m['efectores']['musculos'])} músculos; tic de {a.dt} ms; "
          f"{'aprende' if c.aprendizaje else 'congelado'}", flush=True)
    s = Servidor(cuerpo, a.host, a.puerto, carpeta=a.guardar_en, tiempo_real=a.tiempo_real, guardar_cada_s=a.guardar_cada)
    try:
        s.atender()
    except KeyboardInterrupt:
        print('servidor detenido', flush=True)


if __name__ == '__main__':
    main()
