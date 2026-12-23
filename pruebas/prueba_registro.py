# -*- coding: utf-8 -*-
"""
Prueba del registro del aprendizaje (cerebro/registro.py) y de la escuela por etapas (entrenamiento/escuela.py).
(alrededor de un minuto; desarrolla su propia red pequeña y lo deja todo en una carpeta temporal)

    python pruebas/prueba_registro.py          # CEREBRO_DISPOSITIVO=gpu para el motor de la tarjeta

  1. ve cambios que la media de la vía no ve, y no los ve donde no los hay;
  2. una sinapsis podada y sustituida cuenta como renovada, no como aprendida;
  3. cada músculo tiene su cifra;
  4. se continúa al volver a abrirlo, y el de otro cerebro no se pisa: se aparta;
  5. la escuela examina, practica, guarda, carga y hace su informe; con `control`, las microzonas no cambian.
"""
import json
import os
import shutil
import sys
import tempfile
import time

import numpy as np

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from cerebro import Cerebro  # noqa: E402
from cerebro.registro import RegistroPesos, leer, que_aprenden, resumen  # noqa: E402

FALLOS = []


def comprobar(nombre, ok, detalle=''):
    print(f"  {'✔' if ok else '✘'} {nombre}" + (f'  ({detalle})' if detalle else ''), flush=True)
    if not ok:
        FALLOS.append(nombre)


def sinapsis(r, q):
    n, K = int(r.pop_n[r.pr_src[q]]), int(r.pr_K[q])
    cnt = r.syn_cnt[r.pr_coff[q]:r.pr_coff[q] + n].astype(np.int64)
    return np.nonzero((np.arange(K)[None, :] < cnt[:, None]).ravel())[0] + int(r.pr_off[q])


def main():
    t0, tmp = time.time(), tempfile.mkdtemp(prefix='registro_')
    try:
        c = Cerebro(escala=0.01, semilla=1, verbose=False)
        c.desarrollar(1.0)
        c.madurar()
        r = c.red
        c.guardar(os.path.join(tmp, 'plantilla'))
        print('1-3. Qué ve')
        reg = RegistroPesos(c, os.path.join(tmp, 'pesos'))
        a = reg.mirar('nada', minutos=0.0)
        comprobar('al empezar no ha cambiado nada', max(x['cambio'] for x in a['vias'].values()) == 0 and max(m['cambio'] for m in a['musculos'].values()) == 0,
                  f'{len(a["vias"])} vías, {len(a["musculos"])} músculos')
        claves = [f'{pr.origen}>{pr.destino}' for pr in r.proys]
        solas = [q for q, pr in enumerate(r.proys) if pr.regla == 'stdp' and claves.count(claves[q]) == 1]
        q1, q2 = sorted(solas, key=lambda q: -int(r.pr_nsin[q]))[:2]                     # dos vías con muchas sinapsis
        c.al_dia('syn_w', 'syn_tgt', 'syn_cnt')
        k1, k2 = sinapsis(r, q1), sinapsis(r, q2)
        r.syn_w[k1] = np.where(np.arange(k1.size) % 2, 0.6, 0.4) * r.pr_wmax[q1]         # la mitad sube y la otra mitad baja
        c.a_la_tarjeta('syn_w')
        reg = RegistroPesos(c, os.path.join(tmp, 'otra'))                                # empieza a contar desde aquí
        b0 = reg.mirar('partida')
        r.syn_w[k1] = np.where(np.arange(k1.size) % 2, 0.4, 0.6) * r.pr_wmax[q1]
        cambiadas = np.arange(k2.size) % 4 == 0
        r.syn_tgt[k2[cambiadas]] = (r.syn_tgt[k2[cambiadas]] + 1) % r.n_din              # una de cada cuatro, a otra neurona
        r.syn_w[k2[cambiadas]] = r.pr_wmax[q2]
        zona = r.rango('cbl.zonas.D.purkinje', 'codo_flexor')
        for q, pr in enumerate(r.proys):
            if pr.destino == 'cbl.zonas.D.purkinje' and pr.regla.startswith('cerebelo'):
                k = sinapsis(r, q)
                k = k[(r.syn_tgt[k] >= zona[0]) & (r.syn_tgt[k] < zona[1])]
                r.syn_w[k] *= 0.5
        c.a_la_tarjeta('syn_w', 'syn_tgt')
        b = reg.mirar('cambios')
        x0, x = b0['vias'][claves[q1]], b['vias'][claves[q1]]
        comprobar('la media de la vía no se mueve y el cambio sí', abs(x['peso'] - x0['peso']) < 0.01 and abs(x['cambio'] - 0.2) < 0.005,
                  f'media {x0["peso"]:.3f} -> {x["peso"]:.3f}, cambio {x["cambio"]:.3f}')
        x = b['vias'][claves[q2]]
        comprobar('las sustituidas cuentan como renovadas y no como aprendidas', abs(x['renovadas'] - 0.25) < 0.07 and x['cambio'] < 1e-3,
                  f'renovadas {x["renovadas"]:.2f}, cambio {x["cambio"]:.4f}')
        m = b['musculos']
        otros = max(v['cambio'] for k, v in m.items() if k != 'codo_flexor.d')
        comprobar('solo cambia el músculo tocado', m['codo_flexor.d']['cambio'] > 0.1 and otros == 0,
                  f'codo_flexor.d {b0["musculos"]["codo_flexor.d"]["peso"]:.2f} -> {m["codo_flexor.d"]["peso"]:.2f}; los demás {otros:.3f}')
        d = reg.mirar('quieto')
        comprobar('si no cambia nada más, paso 0 y parecido 1', d['vias'][claves[q1]]['paso'] == 0 and d['vias'][claves[q1]]['parecido'] > 0.999
                  and d['musculos']['codo_flexor.d']['parecido'] > 0.999)
        comprobar('las inhibidoras van aparte', all('inh' not in b['vias'][k]['regla'] for k in que_aprenden(b)) and len(que_aprenden(b, False)) > 0,
                  f'{len(que_aprenden(b))} aprenden, {len(que_aprenden(b, False))} reajustan el freno')

        print('4. Continuar')
        otra = RegistroPesos(c, os.path.join(tmp, 'otra'))
        e = otra.mirar('otra sesión')
        f = leer(os.path.join(tmp, 'otra'))
        comprobar('al abrirlo otra vez sigue contando desde el mismo sitio', e['vias'][claves[q1]]['cambio'] == b['vias'][claves[q1]]['cambio'] and len(f) == 4,
                  f'{len(f)} miradas')
        comprobar('lo leído es lo mirado', f[1]['vias'][claves[q1]] == b['vias'][claves[q1]] and f[1]['musculos'] == b['musculos'])
        comprobar('el resumen nombra la vía y el músculo cambiados', claves[q1][:60] in resumen(f) and 'codo_flexor.d' in resumen(f))
        c2 = Cerebro(escala=0.01, semilla=2, verbose=False)
        RegistroPesos(c2, os.path.join(tmp, 'otra')).mirar('otro cerebro')
        comprobar('el de otro cerebro se aparta, no se pisa', len(leer(os.path.join(tmp, 'otra'))) == 1 and len(leer(os.path.join(tmp, 'otra_1'))) == 4)

        print('5. La escuela')
        from entrenamiento import escuela
        escuela.ALUMNOS = os.path.join(tmp, 'alumnos')
        for nombre, control in (('aprendiz', False), ('testigo', True)):
            s = escuela.Escuela(nombre, os.path.join(tmp, 'plantilla'), control=control, examen=(1, 1.0))
            s.cursar(escuela.leer_plan('comer:0.05,pasos:0.05,vivir:0.02'), repaso=0.5)
            with open(s.ruta, encoding='utf-8') as g:
                x = json.load(g)
            cambio = [k['cambio_microzonas'] for k in x['etapas']]
            comprobar(f'{nombre}: cuatro exámenes de dos lecciones', len(cambio) == 4 and set(x['etapas'][-1]['examen']) == {'comer', 'pasos'}
                      and set(x['maestro']) == {'comer', 'pasos'}, ' '.join(f'{k:.4f}' for k in cambio))
            comprobar(f'{nombre}: las microzonas ' + ('no cambian' if control else 'cambian'), (max(cambio) == 0) == control)
            comprobar(f'{nombre}: informe', all(os.path.getsize(os.path.join(s.carpeta, f'informe.{k}')) > 500 for k in ('md', 'png')))
        antes = s.c.t
        s = escuela.Escuela('aprendiz', examen=(1, 1.0))
        f = s.examen('cargado')
        comprobar('se reanuda con sus pesos', f['cambio_microzonas'] == json.load(open(s.ruta, encoding='utf-8'))['etapas'][-2]['cambio_microzonas'] and not s.nueva and antes > 0,
                  f'{f["cambio_microzonas"]:.4f}')
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print(f"\n{'todo bien' if not FALLOS else 'FALLOS: ' + '; '.join(FALLOS)} ({time.time() - t0:.0f} s)")
    return 1 if FALLOS else 0


if __name__ == '__main__':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass
    sys.exit(main())
