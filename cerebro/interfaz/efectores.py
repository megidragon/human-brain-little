# -*- coding: utf-8 -*-
"""
Capa 1 (salida): MÚSCULOS Y GLÁNDULAS.

Convierte las espigas de las neuronas efectoras en lo que hace el cuerpo:

  * Musculos   motoneuronas -> activación (0-1) de cada músculo.  Cada espiga
               produce una sacudida; la tasa del conjunto de motoneuronas de un
               músculo, filtrada con la constante de la sacudida, da la fuerza
               por una curva fuerza-frecuencia sigmoidal.  La fuerza que mueve
               el esqueleto es la de las unidades motoras reclutadas: solo la
               orden que supera el umbral de reclutamiento (ver Musculos).
  * Ojos       los seis músculos de cada ojo -> dirección de la mirada y párpado.
  * Boca       mandíbula, lengua, deglución y voz.
  * Organos    preganglionares autónomas y neuronas neuroendocrinas -> nivel de
               cada órgano o eje hormonal relativo a su reposo (1 = tono basal).

Parámetros del modelo (elegidos, no medidos): constante de la sacudida (80 ms),
semifuerza a 10 Hz con exponente 2 (dentro del margen de las unidades motoras
lentas), recorrido y constante de tiempo del ojo, umbrales de la deglución, y
el margen del umbral de reclutamiento (media desviación del ruido de disparo).

Con pocas motoneuronas por músculo (1 en la red del 2 %, 2 en la del 5 %, 40 en
la de 8 millones) la tasa de cada músculo es casi solo ruido de disparo.  Cada
motoneurona del modelo hace de un grupo de unidades motoras, y el umbral de
reclutamiento deja casi todo ese ruido por debajo: un músculo en reposo no hace
fuerza.  Con 2 motoneuronas por músculo (red del 2 %), tumbado a oscuras, el cuerpo
despierto se mueve un 10 % de lo que se movía sin umbral, y dormido un 1 %: al dormirse
las motoneuronas bajan al 23 % de su tasa de reposo.  Con una desviación o más se
quedaba casi inmóvil también despierto; un recién nacido despierto no está quieto (los
movimientos generales de Prechtl), y el premio del entrenamiento por imitación necesita
que el cuerpo varíe.
"""
import math

import numpy as np

from ..genoma.salidas import MUSCULOS, SEGMENTOS

LADOS = ('I', 'D')
CONTRARIO = {'I': 'D', 'D': 'I'}


def _acota(x, a, b):
    return a if x < a else (b if x > b else float(x))

MOTORES = ('sal.medular.', 'sal.ocular.', 'sal.masticacion.', 'sal.facial.', 'sal.faringe.', 'sal.cuello.',
           'sal.lengua.', 'sal.respiracion.')


def nombre_musculo(canal):
    """Canal de salida de la red -> nombre anatómico del músculo y lado del cuerpo que mueve."""
    pob, _, grupo = canal.partition(':')
    _, nucleo, lado, resto = pob.split('.')
    if nucleo == 'ocular':
        if resto == 'IV':                         # el nervio troclear decusa: mueve el ojo contrario
            return f'ojo_oblicuo_superior_{CONTRARIO[lado]}'
        return f'ojo_recto_lateral_{lado}' if resto == 'VI' else f'ojo_{grupo}_{lado}'
    if nucleo == 'lengua':
        return f'lengua_{grupo}_{lado}'
    if nucleo == 'respiracion':
        return f'diafragma_{lado}'
    return f'{grupo}_{lado}'


def nombre_organo(canal):
    pob, _, grupo = canal.partition(':')
    _, _, lado, resto = pob.split('.')
    return (grupo or resto), lado


class Musculos:
    """Motoneuronas -> activación de cada músculo (0 relajado ... 1 contracción máxima)."""

    N_LISO = 20          # motoneuronas por músculo a partir de las cuales basta la constante de la sacudida
    K_RUIDO = 0.5        # el umbral de reclutamiento: el reposo más media desviación del ruido de disparo (valor elegido)

    def __init__(self, nervios, tau_ms=80.0, r50=10.0, n=2.0, k_ruido=None):
        self.r50, self.n = float(r50), float(n)
        if k_ruido is not None:              # el del genoma que aprende (genoma/aprendizaje.py)
            self.K_RUIDO = float(k_ruido)
        sel = [k for k, c in enumerate(nervios.canales) if c.startswith(MOTORES)]
        self.sel = np.array(sel)
        self.canales = [nervios.canales[k] for k in sel]
        self.nombres = [nombre_musculo(c) for c in self.canales]
        self.idx = {m: k for k, m in enumerate(self.nombres)}
        self.neuronas = nervios.canal_n[self.sel]
        # con muy pocas motoneuronas la tasa del conjunto es casi solo ruido de disparo: el filtro se
        # alarga (hasta 300 ms) como si cada neurona del modelo fuera un grupo de unidades asíncronas
        self.tau = np.minimum(300.0, float(tau_ms) * np.sqrt(np.maximum(1.0, self.N_LISO / self.neuronas)))
        reposo = {h.nombre: h.objetivo for h in nervios.sal.values()}
        self.hz = np.array([reposo[c.partition(':')[0]] for c in self.canales], np.float64)
        self.reposo = self.hz.copy()
        self.act = self._curva(self.hz)
        self.act0 = self.act.copy()                      # activación con la tasa de reposo de cada núcleo
        # RECLUTAMIENTO (principio del tamaño, Henneman 1957).  Un músculo relajado no hace fuerza: con la
        # orden de reposo no se recluta ninguna unidad motora (el tono de reposo de un músculo relajado es
        # el de sus tejidos, sin actividad eléctrica: Simons y Mense 1998).  La orden de reposo de cada
        # núcleo, con su ruido de disparo, se queda por debajo del umbral; las unidades se reclutan a
        # medida que la orden lo supera.  El ruido es el de una tasa de Poisson filtrada: desviación
        # √(tasa / (2·τ·n)) con n motoneuronas.
        ruido = np.sqrt(self.reposo / (2.0 * self.tau * 1e-3 * self.neuronas))
        self.umbral = self.reposo + self.K_RUIDO * ruido
        self.fuerza = np.zeros_like(self.act)            # fuerza de las unidades reclutadas (0-1)
        # los 40 músculos del cuerpo, por lado, en el orden de las motoneuronas (flexor, extensor por segmento)
        self.cuerpo = {lado: np.array([self.idx[f'{m}_{lado}'] for m in MUSCULOS]) for lado in LADOS}
        self.tono = float(np.mean([self.act0[k].mean() for k in self.cuerpo.values()]))   # tono de reposo de los músculos del cuerpo

    def _curva(self, hz):
        x = np.maximum(hz, 0.0) ** self.n
        return x / (x + self.r50 ** self.n)

    def paso(self, espigas, dt_ms):
        k = np.exp(-dt_ms / self.tau)
        self.hz = self.hz * k + (espigas[self.sel] / self.neuronas) * (1.0 - k) / (dt_ms * 1e-3)
        self.act = self._curva(self.hz)
        self.fuerza = self._curva(self.hz - self.umbral)
        return self.act

    def __getitem__(self, nombre):
        return float(self.act[self.idx[nombre]])

    def sobre_reposo(self, nombre):
        """Activación de un músculo menos la de su tono de reposo."""
        k = self.idx[nombre]
        return float(self.act[k] - self.act0[k])

    def relativa(self, nombre):
        """Activación de un músculo en proporción a la de su tono de reposo (1 = reposo, 0 = relajado)."""
        k = self.idx[nombre]
        return float(self.act[k] / max(self.act0[k], 1e-3))

    def par(self, nombres):
        """Media de la activación de un músculo en los dos lados."""
        return 0.5 * (self[nombres + '_I'] + self[nombres + '_D'])

    def f(self, nombre):
        """Fuerza de las unidades reclutadas de un músculo (0 relajado ... 1)."""
        return float(self.fuerza[self.idx[nombre]])

    def f_par(self, nombres):
        """Media de la fuerza de un músculo en los dos lados."""
        return 0.5 * (self.f(nombres + '_I') + self.f(nombres + '_D'))

    def articulaciones(self, capacidad=None):
        """Par neto y rigidez de cada articulación con la fuerza reclutada: par = flexor - extensor
        (-1 ... +1), rigidez = flexor + extensor (cocontracción).  `capacidad`: fuerza disponible de
        cada músculo ({lado: vector}, 1 = íntegra), que la fatiga y la enfermedad reducen."""
        out = {}
        for lado in LADOS:
            a = self.fuerza[self.cuerpo[lado]]
            if capacidad is not None:
                a = a * capacidad[lado]
            for s, seg in enumerate(SEGMENTOS):
                f, e = float(a[2 * s]), float(a[2 * s + 1])
                out[f'{seg}_{lado}'] = dict(par=f - e, rigidez=f + e)
        return out

    def como_dict(self):
        return {m: round(float(a), 4) for m, a in zip(self.nombres, self.act)}


class Ojos:
    """Los músculos extraoculares mueven cada ojo; el elevador y el orbicular, el párpado.

    Convenio: azimut + a la derecha, elevación + arriba (grados, respecto de la cabeza).
    La posición sigue a la diferencia de activación entre agonista y antagonista (como
    la tasa de las motoneuronas oculares codifica la posición del ojo) con una
    constante de tiempo de 150 ms.  El párpado lo abre el tono del elevador, despacio, y lo
    cierra deprisa el orbicular."""
    AZ_MAX, EL_MAX, GANANCIA, TAU, TAU_PARPADO = 45.0, 35.0, 2.0, 150.0, 60.0
    TAU_ELEVADOR = 1000.0    # el párpado cae despacio al adormecerse (valor elegido)
    CIERRE = 0.6             # fracción del tono de reposo del elevador que solo sostiene el párpado (valor elegido)

    def __init__(self):
        self.estado = {lado: dict(azimut=0.0, elevacion=0.0, parpado=0.85, elevador=1.0) for lado in LADOS}

    def paso(self, m, dt_ms):
        k = 1.0 - math.exp(-dt_ms / self.TAU)
        kp = 1.0 - math.exp(-dt_ms / self.TAU_PARPADO)
        ke = 1.0 - math.exp(-dt_ms / self.TAU_ELEVADOR)
        for lado, e in self.estado.items():
            fuera = -1.0 if lado == 'I' else 1.0                 # la abducción aleja el ojo de la nariz
            az = self.AZ_MAX * self.GANANCIA * fuera * (m[f'ojo_recto_lateral_{lado}'] - m[f'ojo_recto_medial_{lado}'])
            el = self.EL_MAX * self.GANANCIA * 0.5 * (
                m[f'ojo_recto_superior_{lado}'] + m[f'ojo_oblicuo_inferior_{lado}']
                - m[f'ojo_recto_inferior_{lado}'] - m[f'ojo_oblicuo_superior_{lado}'])
            e['azimut'] += k * (_acota(az, -self.AZ_MAX, self.AZ_MAX) - e['azimut'])
            e['elevacion'] += k * (_acota(el, -self.EL_MAX, self.EL_MAX) - e['elevacion'])
            # párpado: el elevador lo abre venciendo lo que lo cierra (su peso, la elasticidad de los tejidos y el
            # tono del orbicular), que equivale a CIERRE de su tono de reposo; con ese tono, el de la vigilia, el
            # párpado queda en 0,85.  Si el elevador se relaja, como al dormirse, el párpado cae.  Sigue al tono
            # del elevador en un segundo: a escala pequeña cada elevador son una o dos motoneuronas, y sin ese
            # filtro el párpado de un cerebro dormido se abría y se cerraba con el ruido de su disparo.  El
            # orbicular lo cierra deprisa (el parpadeo) al contraerse por encima de su reposo; relajarse no lo abre.
            ev = e.get('elevador', 1.0)          # los estados guardados antes no lo tienen
            ev += ke * (m.relativa(f'ojo_elevador_parpado_{lado}') - ev)
            e['elevador'] = ev
            elev = (ev - self.CIERRE) / (1.0 - self.CIERRE)
            ab = 0.85 * elev - 4.0 * max(0.0, m.sobre_reposo(f'cara_superior_{lado}'))
            e['parpado'] += kp * (_acota(ab, 0.0, 1.0) - e['parpado'])
        return self.estado


class Boca:
    """Mandíbula, lengua, deglución y voz.

    El alimento que el mundo acerca a los labios solo entra si la mandíbula está abierta
    o la lengua fuera (rechazar es no abrir); mientras está en la boca se saborea y se
    huele.  Cada `alimento` es un bocado.  Pasa al estómago según `deglucion`:

        'refleja'      (por omisión) solo, `t_oral_ms` después de entrar: el cuerpo completa
                       la deglución con cualquier bocado, también el agua y lo que no sabe a
                       nada (decisión del modelo)
        'voluntaria'   solo cuando la red contrae la faringe (núcleo ambiguo) por encima de
                       un umbral.  El generador de la deglución del genoma lo hace por sí
                       solo con lo dulce, lo salado y el umami (el genoma no tiene
                       mecanorreceptores en la faringe: dispara por el gusto); lo amargo, lo
                       ácido y lo insípido se quedan en la boca hasta que la red aprenda a
                       tragarlos o el mundo los retire
    """
    T_REFRACTARIO = 600.0

    def __init__(self, deglucion='refleja', t_oral_ms=600.0):
        if deglucion not in ('refleja', 'voluntaria'):
            raise ValueError("deglucion: 'refleja' o 'voluntaria'")
        self.deglucion, self.t_oral = deglucion, float(t_oral_ms)
        self._en_boca = 0.0
        self.apertura, self.v_apertura = 0.15, 0.0       # 0 cerrada ... 1 abierta del todo
        self.lengua = 0.0                                # -1 retraída ... +1 fuera
        self.voz = 0.0                                   # 0 ... 1
        self.faringe = 0.08
        self.contenido = None                            # bocado que hay ahora en la boca
        self._espera = 0.0

    def paso(self, m, dt_ms, alimento=None):
        """Devuelve el bocado tragado en este tic (o None)."""
        k = 1.0 - math.exp(-dt_ms / 100.0)
        obj = _acota(0.15 + 2.5 * (m.par('apertura_mandibula') - m.par('cierre_mandibula')), 0.0, 1.0)
        antes = self.apertura
        self.apertura += k * (obj - self.apertura)
        self.v_apertura = (self.apertura - antes) / (dt_ms * 1e-3)
        obj = _acota(3.0 * (m.par('lengua_protrusion') - m.par('lengua_retraccion')), -1.0, 1.0)
        self.lengua += k * (obj - self.lengua)
        self.voz += k * (_acota((m.par('laringe') - 0.15) / 0.5, 0.0, 1.0) - self.voz)
        if self.contenido is not None:
            self._en_boca += dt_ms
        elif alimento is not None and (self.apertura > 0.3 or self.lengua > 0.3):
            self.contenido, self._en_boca = dict(alimento), 0.0
        self.faringe += (1.0 - math.exp(-dt_ms / 300.0)) * (m.par('faringe') - self.faringe)
        self._espera = max(0.0, self._espera - dt_ms)
        tragado = None
        if self.deglucion == 'refleja':
            if self.contenido is not None and self._en_boca >= self.t_oral:
                tragado, self.contenido = self.contenido, None
        elif self.faringe > 0.3 and self._espera == 0.0:
            self._espera = self.T_REFRACTARIO
            tragado, self.contenido = self.contenido, None
        return tragado

    def estado(self, m):
        return dict(mandibula=round(self.apertura, 3), mordida=round(m.par('cierre_mandibula'), 3),
                    lengua=round(self.lengua, 3), voz=round(self.voz, 3), con_bocado=self.contenido is not None)


class Organos:
    """Salidas autónomas y neuroendocrinas: nivel de cada una relativo a su tono de reposo.

    1 = descarga tónica (la tasa de reposo de la población); 2 = el doble; 0 = silencio.
    Los órganos responden despacio: la tasa se promedia con 1,5 s (autónomo) o 5 s
    (hormonas), en tiempo simulado."""

    def __init__(self, nervios, tau_autonomo_ms=1500.0, tau_endocrino_ms=5000.0):
        sel = [k for k, c in enumerate(nervios.canales) if c.startswith(('sal.auto.', 'sal.endo.'))]
        self.sel = np.array(sel)
        self.canales = [nervios.canales[k] for k in sel]
        self.neuronas = nervios.canal_n[self.sel]
        reposo = {h.nombre: h.objetivo for h in nervios.sal.values()}
        self.reposo = np.array([reposo[c.partition(':')[0]] for c in self.canales], np.float64)
        self.tau = np.array([tau_endocrino_ms if c.startswith('sal.endo.') else tau_autonomo_ms for c in self.canales])
        self.hz = self.reposo.copy()
        self.de = {}                                     # órgano -> índices de sus canales (uno por lado)
        for k, c in enumerate(self.canales):
            self.de.setdefault(nombre_organo(c)[0], []).append(k)
        self.lado = [nombre_organo(c)[1] for c in self.canales]

    def paso(self, espigas, dt_ms):
        k = np.exp(-dt_ms / self.tau)
        self.hz = self.hz * k + (espigas[self.sel] / self.neuronas) * (1.0 - k) / (dt_ms * 1e-3)

    def __getitem__(self, organo):
        """Nivel medio (los dos lados) de un órgano o eje hormonal, relativo al reposo."""
        ks = self.de[organo]
        return float(np.mean(self.hz[ks] / self.reposo[ks]))

    def de_lado(self, organo, lado):
        for k in self.de[organo]:
            if self.lado[k] == lado:
                return float(self.hz[k] / self.reposo[k])
        return self[organo]

    def como_dict(self):
        return {o: round(self[o], 3) for o in self.de}
