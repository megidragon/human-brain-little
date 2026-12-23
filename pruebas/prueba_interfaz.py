# -*- coding: utf-8 -*-
"""
Prueba de la interfaz: ¿el cuerpo y el mundo siguen bien conectados al cerebro?
(unos 8 minutos a escala 0.05 y 20 a escala 0.25, medidos con 2 y 3 hilos)

    python pruebas/prueba_interfaz.py [escala] [carpeta_del_estado]

Usa el cerebro adulto guardado a esa escala (0.05 por omisión) y comprueba, con
márgenes amplios:

  1. que cada neurona receptora tiene un órgano de los sentidos que la gobierna y
     cada neurona efectora un músculo o un órgano que la lee;
  2. la codificación de cada sentido (lado, lugar y cualidad correctos);
  3. el medio interno por sí solo (energía, sed, cansancio, infección y fiebre);
  4. los bucles cerrados con el cerebro real (sabor y dopamina, pupila,
     respiración, hambre, orden motora cruzada y mando de juego), los reflejos
     innatos (retirada, deglución, vestíbulo-ocular, mirada y defensa del frío)
     y el sueño (con mucha presión de sueño se duerme; con poca, se despierta);
  5. el protocolo por TCP y la persistencia.

Termina con código 0 si todo pasa y 1 si algo falla.
"""
import os
import shutil
import sys
import tempfile
import threading
import time

import numpy as np

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from cerebro import Cerebro  # noqa: E402
from cerebro.genoma.salidas import SEGMENTOS  # noqa: E402
from cerebro.interfaz import Cuerpo, MedioInterno  # noqa: E402
from cerebro.interfaz.cuerpo import Esqueleto  # noqa: E402
from cerebro.interfaz.efectores import Boca  # noqa: E402
from cerebro.interfaz.juego import Jugador, Mando, musculos_de  # noqa: E402
from cerebro.interfaz.protocolo import Cliente, Servidor  # noqa: E402
from cerebro.sueno import PRESION_TONICA  # noqa: E402

FALLOS = []
DT = 20


def comprobar(nombre, ok, detalle=''):
    print(f"  {'✔' if ok else '✘'} {nombre}" + (f'  ({detalle})' if detalle else ''), flush=True)
    if not ok:
        FALLOS.append(nombre)


def cargar(escala, carpeta):
    c = Cerebro(escala=escala, semilla=1, verbose=False)
    c.cargar(carpeta)
    c.sueno.fija = PRESION_TONICA        # la presión de sueño quieta, con la adenosina tónica (el sueño, aparte)
    return c


def tasa_de(c, patron, p0, t0):
    r, i = c.red, c.ids(patron)
    return float((r.pop_cuenta[i] - p0[i]).sum() / (r.pop_n[i].sum() * (c.t - t0) * 1e-3))


def correr(cu, seg, obs=None, fn=None):
    """Avanza `seg` segundos; devuelve (media de fn(acción), última acción, marcas para medir tasas)."""
    c = cu.c
    p0, t0 = c.red.pop_cuenta.copy(), c.t
    v = []
    for _ in range(int(seg * 1000 / DT)):
        a = cu.paso(obs)
        if fn:
            v.append(fn(a))
    return (np.mean(v, axis=0) if v else None), a, (p0, t0)


# =============================================================================== 1
def cobertura(cu):
    print('1 · Nervios: ninguna neurona de entrada o salida queda suelta')
    N, red = cu.N, cu.c.red
    comprobar('las receptoras y efectoras de la interfaz son las del genoma',
              N.n_receptoras == sum(h.n for h in N.ent.values()) and N.n_efectoras == sum(h.n for h in N.sal.values()),
              f'{N.n_receptoras} receptoras, {N.n_efectoras} efectoras')
    a, b = min(h.ini for h in N.ent.values()), max(h.fin for h in N.ent.values())
    red.tasa_ent[a:b] = np.nan
    cu._ver({'imagen': np.full((8, 8), 0.5, np.float32)}, DT)
    cu._oir({}, DT)
    cu._oler(None, None, DT)
    cu._saborear(None, None, DT)
    cu._tocar({}, None, DT)
    cu._moverse(None)
    cu.vestibulo.sentir()
    cu.intero.sentir(cu.medio.senales())
    sueltas = int(np.isnan(red.tasa_ent[a:b]).sum())
    comprobar('cada neurona receptora la gobierna un órgano de los sentidos', sueltas == 0, f'{sueltas} sin dueño')
    cu.N.reposo()
    usados = set(cu.musculos.sel.tolist()) | set(cu.organos.sel.tolist())
    comprobar('cada canal efector lo lee un músculo o un órgano',
              len(usados) == len(N.canales) == len(cu.musculos.sel) + len(cu.organos.sel),
              f'{len(cu.musculos.sel)} músculos + {len(cu.organos.sel)} órganos de {len(N.canales)} canales')
    m = cu.manifiesto()
    comprobar('el manifiesto describe la observación y la acción',
              set(m['observacion']) >= {'vista', 'oido', 'olfato', 'gusto', 'tacto'} and 'musculos' in m['accion'])


# =============================================================================== 2
def codificacion(cu):
    print('2 · Codificación de cada sentido (sin hacer avanzar la red)')
    N, red = cu.N, cu.c.red

    def media(nombre, grupo=None):
        a, b = N.ent[nombre].tramo(grupo)
        return float(red.tasa_ent[a:b].mean())

    # vista: un punto claro en el campo visual izquierdo
    img = np.full((40, 80), 0.2, np.float32)
    img[14:26, 12:24] = 1.0
    for _ in range(3):
        cu._ver({'imagen': img, 'proyeccion': 'angular', 'campo': [120, 90]}, DT)
    on = {k: media(f'ent.retina.{k[0]}.{k[1]}', 'ON') for k in (('I', 'nasal'), ('I', 'temporal'), ('D', 'nasal'), ('D', 'temporal'))}
    comprobar('un punto a la izquierda cae en la retina nasal izquierda y la temporal derecha',
              on['I', 'nasal'] > on['I', 'temporal'] + 1 and on['D', 'temporal'] > on['D', 'nasal'] + 1,
              ', '.join(f'{k[0]} {k[1]} {v:.1f} Hz' for k, v in on.items()))
    cu.vista.ver('I', np.full((8, 8), 0.9, np.float32), DT)
    luz = media('ent.retina.I.iprgc')
    cu.vista.ver('I', np.zeros((8, 8), np.float32), DT)
    comprobar('las células con melanopsina miden la luz total', luz > 5 * max(media('ent.retina.I.iprgc'), 0.5),
              f'{luz:.1f} Hz con luz, {media("ent.retina.I.iprgc"):.1f} a oscuras')
    # oído: un tono agudo a la derecha
    for _ in range(3):
        cu._oir({'fuentes': [dict(hz=4000, db=70, azimut=80, distancia=1.0)]}, DT)
    h = N.ent['ent.coclea.D.ganglio_espiral']
    por_banda = [media(h.nombre, g) for g in h.orden]
    banda = int(np.argmax(por_banda))
    comprobar('un tono de 4 kHz excita su banda y más el oído del lado de la fuente',
              abs(cu.oido.centros[banda] - 4000) < 1500
              and media('ent.coclea.D.ganglio_espiral', h.orden[banda]) > media('ent.coclea.I.ganglio_espiral', h.orden[banda]) + 1,
              f'banda de {cu.oido.centros[banda]:.0f} Hz; D {por_banda[banda]:.1f} Hz, I {media("ent.coclea.I.ganglio_espiral", h.orden[banda]):.1f} Hz')
    # olfato: código combinatorio estable y distinto para cada olor
    def patron_olor(olor):
        cu.olfato.adapta['I'].media[:] = 0.0
        cu.olfato.oler('I', DT, {olor: 0.6})
        hz = N.ent['ent.olfato.I.orn']
        return red.tasa_ent[hz.ini:hz.fin].copy()
    f1, f2, m1 = patron_olor('fruta'), patron_olor('fruta'), patron_olor('moho')
    comprobar('cada olor tiene su código y siempre el mismo',
              np.allclose(f1, f2) and np.corrcoef(f1, m1)[0, 1] < 0.8 and f1.max() > 10,
              f'correlación fruta-moho {np.corrcoef(f1, m1)[0, 1]:+.2f}')
    # gusto
    cu.gusto.saborear('I', DT, {'dulce': 0.8})
    g = {q: media('ent.gusto.I.ganglios', q) for q in N.ent['ent.gusto.I.ganglios'].orden}
    comprobar('el dulce excita solo la línea del dulce', g['dulce'] > 12 and max(v for q, v in g.items() if q != 'dulce') < 4,
              ', '.join(f'{q} {v:.1f}' for q, v in g.items()))
    # piel
    cu.piel.sentir(DT, contactos=[dict(parte='mano', lado='D', presion=0.6)])
    t = {(lado, p): media(f'ent.tacto.{lado}.cuerpo', p) for lado in 'ID' for p in ('mano', 'pie')}
    d0 = media('ent.dolor.D.cuerpo', 'mano')
    cu.piel.sentir(DT, contactos=[dict(parte='mano', lado='D', presion=2.5)])
    d1 = media('ent.dolor.D.cuerpo', 'mano')
    comprobar('un contacto en la mano derecha excita solo esa piel; si aprieta demasiado, duele',
              t['D', 'mano'] > 3 * max(t['I', 'mano'], t['D', 'pie']) and d1 > 5 * max(d0, 0.5),
              f'tacto {t["D", "mano"]:.1f} Hz (otras {t["I", "mano"]:.1f}); nociceptores {d0:.1f} -> {d1:.1f} Hz')
    cu.piel.sentir(DT, temperatura={'mano_I': 42.0, 'pie_D': 15.0})
    comprobar('el calor y el frío van por fibras distintas',
              media('ent.calor.I.piel', 'mano') > 2 * media('ent.frio.I.piel', 'mano')
              and media('ent.frio.D.piel', 'pie') > 2 * media('ent.calor.D.piel', 'pie'))
    # propiocepción: el codo derecho flexionado estira el extensor
    q = {lado: np.zeros(10) for lado in 'ID'}
    q['D'][7] = 0.8                                           # codo
    cero = {lado: np.zeros(10) for lado in 'ID'}
    cu.propio.sentir(q, cero, {lado: np.zeros(20) for lado in 'ID'})
    hz = N.ent['ent.propio.D.cuerpo']
    r = red.tasa_ent[hz.ini:hz.fin]
    mus, huso = cu.propio.musculo['D'], ~cu.propio.tendon['D']
    ext, fle = r[(mus == 15) & huso].mean(), r[(mus == 14) & huso].mean()
    comprobar('flexionar el codo estira los husos del extensor y descarga los del flexor', ext > fle + 5,
              f'extensor {ext:.1f} Hz, flexor {fle:.1f} Hz')
    # articulaciones que da el mundo: mandan mientras llegan; después el esqueleto propio vuelve a seguir a los músculos
    cu._moverse({'codo_D': 0.8})
    dado = bool(cu.esqueleto.externo['D'][7]) and cu.esqueleto.q['D'][7] == 0.8
    cu._moverse(None)
    comprobar('el ángulo que da el mundo manda en ese tic y la articulación queda libre en el siguiente',
              dado and not cu.esqueleto.externo['D'].any())
    cu.esqueleto.q['D'][7] = 0.0
    # una articulación sujeta: el ángulo es el que le ponen y la intención sigue siendo la del cerebro
    e, fuerza = Esqueleto(), np.zeros(len(SEGMENTOS))
    fuerza[7] = 0.1                                    # el codo tira hacia la flexión: iría a 5 · 0,1 = 0,5
    for _ in range(60):
        e.imponer({'codo_D': dict(angulo=-0.4, velocidad=0.0, carga=1.0)})
        e.paso({'I': fuerza, 'D': fuerza}, 50)
    sujeta, quiere = e.q['D'][7], e.libre['D'][7]
    for _ in range(60):
        e.imponer(None)
        e.paso({'I': fuerza, 'D': fuerza}, 50)
    comprobar('de una articulación sujeta se sabe a dónde iría si la soltaran, y al soltarla va allí',
              sujeta == -0.4 and abs(quiere - 0.5) < 0.01 and abs(e.q['D'][7] - quiere) < 0.01 and e.q['I'][7] == e.libre['I'][7],
              f'sujeta en {sujeta:.2f}, iría a {quiere:.2f}')
    # vestíbulo y sensores internos
    cu.vestibulo.sentir(giro=(2.0, 0.0, 0.0))
    comprobar('girar la cabeza a la izquierda excita el canal horizontal izquierdo y frena el derecho',
              media('ent.vestibular.I.ganglio', 'canal_horizontal') > media('ent.vestibular.D.ganglio', 'canal_horizontal') + 10)
    cu.intero.sentir({'glucosa': -0.8, 'grelina_hambre': 0.9})
    comprobar('los sensores internos suben y bajan alrededor de su tasa de reposo',
              media('ent.humoral.M.sensores', 'glucosa') < 2 and media('ent.humoral.M.sensores', 'grelina_hambre') > 15)
    cu.N.reposo()


# =============================================================================== 3
class _Organos:
    """Órganos de mentira con un nivel fijo, para probar el medio interno sin cerebro."""

    def __init__(self, **niveles):
        self.niveles = niveles

    def __getitem__(self, k):
        return self.niveles.get(k, 1.0)

    def de_lado(self, k, lado):
        return self[k]


class _Musculos:
    def __init__(self, **act):
        self.act = act

    def par(self, k):
        return self.act.get(k, 0.083)


def medio_interno():
    print('3 · El medio interno por sí solo (órganos en su tono de reposo)')
    reposo = {lado: np.full(20, 0.083) for lado in 'ID'}
    org = _Organos()

    def vivir(m, horas, organos=org, act=reposo, **kw):
        for _ in range(int(horas * 3600 / m.K / (DT * 1e-3))):
            m.paso(DT, organos, act, **kw)

    m = MedioInterno(600)
    vivir(m, 24)
    comprobar('un día en reposo a 22 °C no saca al cuerpo de sus márgenes',
              36.0 < m.temperatura < 38.0 and m.salud == 1.0 and 0.9 < m.co2 < 1.1,
              f'{m.temperatura:.2f} °C, agua {m.agua:.3f}, glucosa {m.glucosa:.2f}')
    comprobar('un día sin comer ni beber da hambre y sed', m.senales()['grelina_hambre'] > 0.3 and m.senales()['osmolaridad'] > 0.5,
              f"hambre {m.grelina:.2f}, osmolaridad {m.osmolaridad():.3f}")
    g0, h0, o0 = m.glucosa, m.grelina, m.senales()['osmolaridad']
    m.ingerir(dict(nutrientes=4.0, agua=0.08, volumen=0.5))
    vivir(m, 2)
    comprobar('comer y beber los corrige',
              m.glucosa > g0 and m.grelina < 0.5 * h0 and m.senales()['osmolaridad'] < 0.5 * o0,
              f'glucosa {g0:.2f} -> {m.glucosa:.2f}, hambre {h0:.2f} -> {m.grelina:.2f}, osmolaridad {m.osmolaridad():.3f}')
    # cansancio
    m = MedioInterno(60)
    esfuerzo = {lado: np.full(20, 0.083) for lado in 'ID'}
    esfuerzo['D'][12:20] = 0.8                                # el brazo derecho a tope
    for _ in range(int(30 / (DT * 1e-3))):
        m.paso(DT, org, esfuerzo, diafragma=1.0)
    f, cap, arde = m.fatiga['D'][12:20].mean(), m.capacidad()['D'][12:20].mean(), m.dolor_sordo()['brazo_D']
    for _ in range(int(180 / (DT * 1e-3))):
        m.paso(DT, org, reposo)
    comprobar('el esfuerzo sostenido cansa el músculo, le quita fuerza y se recupera con el reposo',
              f > 0.3 and cap < 0.85 and m.fatiga['D'][12:20].mean() < 0.1,
              f'fatiga {f:.2f}, fuerza disponible {cap:.2f}; tras 3 min {m.fatiga["D"][12:20].mean():.2f}')
    # infección y fiebre
    m = MedioInterno(600)
    m.infectar(0.15)
    pico = dict(pirogenos=0.0, malestar=0.0, senal=0.0, ado=0.0)
    for _ in range(int(30 * 3600 / 600 / (DT * 1e-3))):
        m.paso(DT, org, reposo)
        pico = dict(pirogenos=max(pico['pirogenos'], m.pirogenos), malestar=max(pico['malestar'], m.malestar),
                    senal=min(pico['senal'], m.senales()['temperatura_central']), ado=max(pico['ado'], m.adenosina_extra()))
    comprobar('una infección da pirógenos, malestar y sueño, sube el punto de ajuste térmico y se cura',
              pico['pirogenos'] > 0.2 and pico['malestar'] > 0.2 and pico['senal'] < -0.3 and pico['ado'] > 0.1
              and m.infeccion < 0.02 and m.inmunidad > 0.3,
              f"punto de ajuste +{2.5 * pico['pirogenos']:.1f} °C, malestar máx {pico['malestar']:.2f}, defensas {m.inmunidad:.2f}")
    m = MedioInterno(600)
    m.infectar(0.15)
    vivir(m, 1, organos=_Organos(termogenesis=2.0, vasoconstriccion=1.8))
    comprobar('si el simpático responde (termogénesis y vasoconstricción), la temperatura sube: fiebre',
              38.0 < m.temperatura < 41.5, f'{m.temperatura:.2f} °C al cabo de una hora')
    m = MedioInterno(60)
    m.herir('mano_D', 0.6)
    comprobar('una herida duele de forma sostenida y sensibiliza', m.dolor_sordo()['mano_D'] > 0.5 and m.sensibilizacion() > 0.2)
    m.paso(DT, org, reposo)
    primero = list(m.sucesos)
    m.paso(DT, org, reposo)
    comprobar('lo que el mundo le hace al cuerpo se notifica en el tic siguiente, una sola vez',
              primero == ['herida:mano_D'] and m.sucesos == [], f'{primero}')
    # boca
    b = Boca()
    fruta = dict(sabores={'dulce': 0.8}, nutrientes=1.0)
    cerrada, abierta = _Musculos(cierre_mandibula=0.3), _Musculos(apertura_mandibula=0.4)
    for _ in range(25):
        b.paso(cerrada, DT, fruta)
    no_entra = b.contenido is None
    tragos = sum(b.paso(abierta, DT, fruta) is not None for _ in range(100))
    comprobar('con la boca cerrada no entra nada; abierta, el bocado se saborea y se traga', no_entra and tragos >= 2,
              f'{tragos} bocados en 2 s')


# =============================================================================== 4
def bucles(escala, carpeta):
    print('4 · Bucles cerrados con el cerebro real')
    c = cargar(escala, carpeta)
    cu = Cuerpo(c, dt_ms=DT, fisiologia=False)
    da = lambda a: [c.q.nivel('DA', 'accumbens')]          # noqa: E731
    hab = lambda marca: tasa_de(c, 'epi.habenula.*.lateral', *marca)  # noqa: E731
    # la dopamina del accumbens varía sola, de un par de segundos a otro, casi tanto como la mueve una gota (en la
    # red del 5 %, el amargo la baja una décima de media y alguna gota apenas nada): cada sabor se da 4 veces,
    # alternando, y cada gota se compara con los 2 s de antes, tras 6 s sin sabor
    gotas = {'dulce': [], 'amargo': []}
    for _ in range(4):
        for sabor, medidas in gotas.items():
            correr(cu, 6.0)
            antes, _, marca0 = correr(cu, 2.0, None, da)
            hab0 = hab(marca0)
            durante, _, marca = correr(cu, 2.0, {'gusto': {sabor: 0.9}}, da)
            medidas.append((antes[0], durante[0], hab0, hab(marca)))
    base, dulce, _, _ = np.mean(gotas['dulce'], axis=0)
    base2, amargo, hab0, hab1 = np.mean(gotas['amargo'], axis=0)
    comprobar('una gota dulce sube la dopamina del accumbens', dulce > 1.08 * base,
              f'{base:.2f} -> {dulce:.2f}, media de 4 gotas')
    comprobar('una gota amarga excita la habénula lateral y baja la dopamina', hab1 > 1.25 * hab0 and amargo < base2,
              f'habénula {hab0:.1f} -> {hab1:.1f} Hz; dopamina {base2:.2f} -> {amargo:.2f}, media de 4 gotas')
    # hambre impuesta en los sensores
    _, _, marca = correr(cu, 3.0)
    a0 = tasa_de(c, 'hpt.arc.*.AgRP', *marca)
    _, _, marca = correr(cu, 3.0, {'interocepcion': {'grelina_hambre': 1.0}})
    a1 = tasa_de(c, 'hpt.arc.*.AgRP', *marca)
    comprobar('la señal de hambre excita las neuronas AgRP del arcuato', a1 > 1.5 * a0, f'{a0:.1f} -> {a1:.1f} Hz')
    # orden motora cruzada y mando
    jug = Jugador(cu)
    brazo = {lado: musculos_de(f'brazo_{lado}') for lado in 'ID'}
    fn = lambda a: [np.mean([a['musculos'][m] for m in brazo['D']]), np.mean([a['musculos'][m] for m in brazo['I']])]   # noqa: E731
    c.corriente('ctx.m1.I.L5_ET', 5.0)
    v, a, _ = correr(cu, 4.0, None, fn)
    ejes = [jug.mando.leer(cu.paso()['musculos'], DT)['ejes']['x'] for _ in range(50)]
    c.corriente('ctx.m1.I.L5_ET', 0.0)
    comprobar('la corteza motora izquierda contrae el brazo derecho (vía cruzada) y empuja el eje x del mando',
              v[0] > 1.2 * v[1] and np.mean(ejes) > 0.05,
              f'activación brazo D {v[0]:.3f}, I {v[1]:.3f}; eje x {np.mean(ejes):+.2f}')
    cu.detalle = 'minimo'
    try:
        jug.paso()
        avisa = False
    except RuntimeError:
        avisa = True
    cu.detalle = 'completo'
    comprobar('el mando avisa si la acción no trae los músculos (detalle mínimo)', avisa)
    # con fisiología: pupila y respiración
    c = cargar(escala, carpeta)
    cu = Cuerpo(c, dt_ms=DT)
    claro, oscuro = np.full((16, 16), 0.9, np.float32), np.zeros((16, 16), np.float32)
    correr(cu, 1.0, {'vista': {'imagen': oscuro}})
    _, a, _ = correr(cu, 4.0, {'vista': {'imagen': claro}})
    p_luz = 0.5 * (a['ojos']['I']['pupila'] + a['ojos']['D']['pupila'])
    _, a, _ = correr(cu, 4.0, {'vista': {'imagen': oscuro}})
    p_osc = 0.5 * (a['ojos']['I']['pupila'] + a['ojos']['D']['pupila'])
    comprobar('la luz cierra la pupila y la oscuridad la abre (reflejo fotomotor en bucle cerrado)', p_osc > p_luz + 0.5,
              f'{p_luz:.2f} mm con luz, {p_osc:.2f} mm a oscuras')
    v0, _, _ = correr(cu, 6.0, {'ambiente': {'aire': 1.0}}, lambda a: [a['respiracion']['ventilacion']])
    correr(cu, 8.0, {'ambiente': {'aire': 0.3}})                  # el CO2 tarda unos segundos en acumularse
    v1, a, _ = correr(cu, 6.0, {'ambiente': {'aire': 0.3}}, lambda a: [a['respiracion']['ventilacion']])
    comprobar('con poco aire sube el CO2 y el cerebro respira más', v1[0] > 1.25 * v0[0] and a['interno']['respiracion']['co2'] > 1.1,
              f"ventilación {v0[0]:.2f} -> {v1[0]:.2f}; CO2 {a['interno']['respiracion']['co2']:.2f}")
    correr(cu, 3.0)
    cu.medio.herir('mano_D', 0.8)
    _, a, _ = correr(cu, 1.0)
    comprobar('una herida entra por los nociceptores de su región', a['sentidos']['dolor'] > 0.01 and a['interno']['dolor']['sensibilizacion'] > 0.2)
    try:
        cu.paso({'tatco': []})
        comprobar('un campo de observación mal escrito se rechaza', False)
    except KeyError:
        comprobar('un campo de observación mal escrito se rechaza', True)
    reflejos(escala, carpeta)
    sueno(escala, carpeta)
    return cu


def reflejos(escala, carpeta):
    """Los reflejos innatos del tronco y la médula, a través del cuerpo (genoma/tronco.py, _reflejos).

    La retirada y la mirada se leen en la activación de los músculos, no en el ángulo: con la red
    del 5 % hay solo 2 motoneuronas por músculo del cuerpo y 4 a 6 por músculo ocular, y el ángulo
    tiembla tanto que no sirve para comprobar nada (el movimiento se mide en docs/INTERFAZ.md)."""
    c = cargar(escala, carpeta)
    cu = Cuerpo(c, dt_ms=DT, fisiologia=False, deglucion='voluntaria')
    brazos = lambda a: [np.mean([a['musculos'][f'{s}_flexor_{lado}'] for s in ('hombro', 'codo', 'muneca')])   # noqa: E731
                        for lado in ('D', 'I')]
    base, dolor = np.zeros(2), np.zeros(2)
    for _ in range(3):
        correr(cu, 1.0)
        base += correr(cu, 1.5, None, brazos)[0] / 3
        dolor += correr(cu, 1.5, {'dolor': [{'parte': 'mano', 'lado': 'D', 'intensidad': 1.0, 'radio': 1.0}]}, brazos)[0] / 3
    d = dolor - base
    comprobar('un estímulo nocivo en la mano derecha contrae los flexores de ese brazo y no los del otro (retirada)',
              d[0] > 0.08 and d[0] > 2 * abs(d[1]),
              f'flexores del brazo derecho {base[0]:.2f} -> {dolor[0]:.2f}; del izquierdo {base[1]:.2f} -> {dolor[1]:.2f}')

    def traga(sabores, seg=3.0):
        cu.boca.contenido, cu.boca._en_boca = dict(sabores=sabores, nutrientes=1.0, agua=0.0, volumen=0.1), 0.0
        for k in range(int(seg * 1000 / DT)):
            if cu.paso(None)['boca']['tragado']:
                return (k + 1) * DT
        cu.boca.contenido = None
        return None
    t_dulce, t_amargo = [], []
    for _ in range(2):
        correr(cu, 2.0)
        t_dulce.append(traga({'dulce': 0.9}))
        correr(cu, 2.0)
        t_amargo.append(traga({'amargo': 0.9}))
    texto = lambda ts: ', '.join(f'a los {t} ms' if t else 'no' for t in ts)          # noqa: E731
    comprobar('con la deglución a cargo de la red, traga los bocados dulces y no los amargos',
              any(t_dulce) and not any(t_amargo), f'dulce: {texto(t_dulce)}; amargo: {texto(t_amargo)}')
    az = lambda a: [0.5 * (a['ojos']['I']['azimut'] + a['ojos']['D']['azimut'])]          # noqa: E731
    correr(cu, 1.0)
    gi, _, _ = correr(cu, 2.0, {'cabeza': {'giro': [2.0, 0, 0]}}, az)
    correr(cu, 1.0)
    gd, _, _ = correr(cu, 2.0, {'cabeza': {'giro': [-2.0, 0, 0]}}, az)
    comprobar('al girar la cabeza los ojos van en sentido contrario (reflejo vestíbulo-ocular)', gi[0] > gd[0] + 8.0,
              f'giro a la izquierda: ojos {gi[0]:+.1f}°; a la derecha: {gd[0]:+.1f}° (+ = derecha)')

    def escena(lado):
        img = np.zeros((48, 96), np.float32)              # mancha de 40° x 60° centrada a 30° del centro
        if lado:
            col = 24 if lado == 'I' else 72
            img[8:40, col - 16:col + 16] = 1.0
        return {'vista': {'imagen': img, 'proyeccion': 'angular', 'campo': [120, 90]}}
    m = lambda a: [a['musculos']['ojo_recto_lateral_I'] + a['musculos']['ojo_recto_medial_D']             # noqa: E731
                   - a['musculos']['ojo_recto_lateral_D'] - a['musculos']['ojo_recto_medial_I']] + az(a)
    izq, der = np.zeros(2), np.zeros(2)
    for _ in range(3):
        correr(cu, 1.0, escena(None))
        izq += correr(cu, 2.0, escena('I'), m)[0] / 3
        correr(cu, 1.0, escena(None))
        der += correr(cu, 2.0, escena('D'), m)[0] / 3
    nombre = 'una mancha de luz a un lado tira de los músculos que llevan los ojos hacia ella (mirada refleja)'
    detalle = (f'tirón hacia la izquierda {izq[0]:+.2f} con la mancha a la izquierda y {der[0]:+.2f} a la derecha; '
               f'ojos {izq[1]:+.1f}° y {der[1]:+.1f}°')
    n_ocular = int(cu.musculos.neuronas[cu.musculos.idx['ojo_recto_medial_I']])
    if n_ocular < 5:        # red del 5 %: 2 motoneuronas en el recto medial, la mirada es ruido
        print(f'  · no se comprueba con {n_ocular} motoneurona(s) por músculo ocular: {nombre}  ({detalle})', flush=True)
    else:
        comprobar(nombre, izq[0] > der[0] + 0.1, detalle)
    c = cargar(escala, carpeta)
    cu = Cuerpo(c, dt_ms=DT, compresion=600)                       # 1 s de la red = 10 min del cuerpo
    correr(cu, 4.0)
    org, a, _ = correr(cu, 12.0, {'ambiente': {'temperatura': 0.0}},
                       lambda a: [a['organos']['termogenesis'], a['organos']['vasoconstriccion']])
    T = a['interno']['temperatura']['central']
    comprobar('a 0 °C el cerebro produce y conserva calor y sostiene la temperatura dos horas (sin respuesta caería a 34 °C)',
              org[0] > 1.15 and org[1] > 1.15 and T > 36.3, f'termogénesis {org[0]:.2f}, vasoconstricción {org[1]:.2f}, {T:.1f} °C')


def sueno(escala, carpeta):
    """El interruptor sueño-vigilia con el cuerpo (cerebro/sueno.py): tumbado y a oscuras, con mucha presión
    de sueño (adenosina 3,6 veces la tónica) se duerme, y con poca (la mitad de la tónica) se despierta."""
    c = cargar(escala, carpeta)
    cu = Cuerpo(c, dt_ms=DT, fisiologia=False)
    cama = {'vista': {'imagen': np.full((16, 16), 0.01, np.float32)}, 'postura': {'tipo': 'tumbado', 'respaldo': False}}
    previo = [None]

    def medida(a):
        ang = np.array([x['angulo'] for x in a['articulaciones'].values()])
        mov = 0.0 if previo[0] is None else float(np.abs(ang - previo[0]).sum()) / (DT * 1e-3)
        previo[0] = ang
        return [mov, max(a['ojos'][l]['parpado'] for l in ('I', 'D')) < 0.35]

    def tramo(presion, seg):
        c.sueno.fija = presion
        correr(cu, seg - 20.0, cama)
        m, _, _ = correr(cu, 20.0, cama, medida)
        return m[0], m[1], c.sueno.vigilia

    m0, ojos0, v0 = tramo(PRESION_TONICA, 30.0)
    m1, ojos1, v1 = tramo(0.9, 80.0)
    m2, ojos2, v2 = tramo(0.0, 80.0)
    comprobar('con mucha presión de sueño, tumbado y a oscuras, se duerme: cierra los ojos y se queda quieto',
              v1 < 0.3 and ojos1 > 0.7 and m1 < 0.5 * m0,
              f'vigilia {v0:.2f} -> {v1:.2f}; ojos cerrados {ojos0:.0%} -> {ojos1:.0%}; movimiento {m0:.1f} -> {m1:.1f}')
    comprobar('con poca presión de sueño se despierta y abre los ojos', v2 > 0.7 and ojos2 < 0.3,
              f'vigilia {v2:.2f}; ojos cerrados {ojos2:.0%}; movimiento {m2:.1f}')


def protocolo(cu):
    print('5 · Protocolo por TCP y persistencia')
    tmp = tempfile.mkdtemp(prefix='cerebro_interfaz_')
    try:
        s = Servidor(cu, puerto=0, carpeta=tmp, verbose=False)
        hilo = threading.Thread(target=s.atender, kwargs=dict(sesiones=1), daemon=True)
        hilo.start()
        t0 = cu.c.t
        with Cliente('127.0.0.1', s.puerto, nombre='prueba') as m:
            man = m.manifiesto
            comprobar('el saludo devuelve el manifiesto', man['tipo'] == 'manifiesto' and man['red']['receptoras'] == cu.N.n_receptoras)
            img = (np.random.default_rng(0).random((24, 32)) * 255).astype(np.uint8)
            a = m.paso({'vista': {'imagen': img}, 'gusto': {'dulce': 0.5}}, dt_ms=40)
            comprobar('un paso con una imagen empaquetada devuelve la acción y avanza el reloj de la red',
                      a['tipo'] == 'accion' and a['t_ms'] == t0 + 40 and len(a['musculos']) == len(cu.musculos.nombres)
                      and a['sentidos']['luz']['I'] > 0.1, f"luz {a['sentidos']['luz']['I']:.2f}")
            f = cu.musculos.fuerza[cu.musculos.cuerpo['D']] * cu.medio.capacidad()['D']
            comprobar('la acción da la fuerza de cada músculo, flexor y extensor, además de su resta y su suma',
                      all(abs(x['flexor'] - f[2 * k]) < 1e-3 and abs(x['extensor'] - f[2 * k + 1]) < 1e-3
                          and abs(x['flexor'] - x['extensor'] - x['par']) < 2e-4 for k, x in
                          enumerate(a['articulaciones'][f'{seg}_D'] for seg in SEGMENTOS)))
            try:
                m.pedir(dict(tipo='paso', dt_ms=15))
                mal = False
            except RuntimeError:
                mal = True
            try:
                m.guardar('../fuera')
                fuera = False
            except RuntimeError:
                fuera = True
            comprobar('una petición incorrecta devuelve un error y la conexión sigue viva', mal and m.estado()['tipo'] == 'estado')
            comprobar('no se puede guardar fuera de la carpeta del servidor', fuera)
            clases = man['sentidos']['olfato']['clases']
            m.configurar(sabores={'caramelo': {'dulce': 1.0}}, olores={'rosa': [1.0] + [0.0] * (clases - 1)})
            a = m.paso({'gusto': {'caramelo': 0.6}, 'olfato': {'rosa': 0.5},
                        'sucesos': [{'tipo': 'ingerir', 'nutrientes': 0.5}]})
            malas = 0
            for tabla in (dict(sabores={'x': {'picante': 1.0}}), dict(olores={'x': [1.0, 0.0]})):
                try:
                    m.configurar(**tabla)
                except RuntimeError:
                    malas += 1
            comprobar('el mundo declara sus sabores y olores (las tablas mal formadas se rechazan) y sus sucesos se notifican',
                      malas == 2 and 'ingesta' in a['interno']['sucesos'] and 'caramelo' in cu.gusto.tabla
                      and 'x' not in cu.gusto.tabla and 'x' not in cu.olfato.tabla, f"sucesos {a['interno']['sucesos']}")
            r = m.guardar('sesion')
            guardado = os.path.exists(os.path.join(r['carpeta'], 'cuerpo.json'))
        hilo.join(5)
        comprobar('guardar deja el cerebro y el cuerpo en disco', guardado)
        antes = cu.medio.estado()
        c2 = Cerebro(escala=cu.c.red.escala, semilla=1, verbose=False)
        cu2 = Cuerpo(c2, dt_ms=DT)
        cu2.cargar(os.path.join(tmp, 'sesion'))
        despues = cu2.medio.estado()
        comprobar('al cargar se recupera el mismo cuerpo, y la presión de sueño', c2.t == cu.c.t and antes['dolor'] == despues['dolor']
                  and antes['energia'] == despues['energia'] and abs(c2.sueno.presion - cu.c.sueno.presion) < 1e-5,
                  f"herida {despues['dolor']['heridas']}; presión de sueño {c2.sueno.presion:.3f}")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main():
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass
    escala = float(sys.argv[1]) if len(sys.argv) > 1 else 0.05
    carpeta = sys.argv[2] if len(sys.argv) > 2 else os.path.join(RAIZ, 'resultados', f'estado_adulto_{escala:g}')
    if not os.path.exists(os.path.join(carpeta, 'cerebro.json')):
        print(f'no hay cerebro adulto en {carpeta}: ejecuta antes pruebas/prueba_rapida.py {escala:g}')
        return 1
    t0 = time.time()
    c = cargar(escala, carpeta)
    cu = Cuerpo(c, dt_ms=DT)
    cobertura(cu)
    codificacion(cu)
    medio_interno()
    cu = bucles(escala, carpeta)
    protocolo(cu)
    print(f'\n{"TODO CORRECTO" if not FALLOS else f"{len(FALLOS)} FALLO(S): " + "; ".join(FALLOS)}'
          f'  ({time.time() - t0:.0f} s)')
    return 1 if FALLOS else 0


if __name__ == '__main__':
    sys.exit(main())
