# -*- coding: utf-8 -*-
"""
Capa 2: el CUERPO.

Une los órganos de los sentidos, los músculos, las glándulas y el medio interno
en un solo objeto con un único método:

        accion = cuerpo.paso(observacion, dt_ms)

`observacion` es lo que el mundo le hace al cuerpo durante ese tic, en magnitudes
físicas; `accion`, lo que el cuerpo hace y cómo está por dentro.  Entre una cosa
y otra el cerebro vive `dt_ms` milisegundos, con su plasticidad y su homeostasis.

EL RELOJ.  El tiempo de la red es el único reloj: el mundo avanza exactamente
`dt_ms` por cada paso (paso a paso bloqueado), vaya la simulación más deprisa o
más despacio que el tiempo real.  La acción que devuelve un paso es la que el
cerebro produjo DURANTE ese tic; el mundo la aplica en el siguiente (un tic de
retardo, del orden del retardo de conducción de un nervio).

LO QUE FALTE EN LA OBSERVACIÓN queda en reposo: sin imagen la retina dispara a
su tasa espontánea, sin sonido la cóclea también, etc.  Si el mundo no simula
articulaciones, el cuerpo lleva un esqueleto propio sin masa para que la
propiocepción sea coherente con lo que ordenan los músculos.

NO HAY CANAL DE RECOMPENSA.  Lo bueno y lo malo entran por los sentidos (un
sabor dulce, un amargo, un dolor, el hambre que cede) y es la red la que los
convierte en dopamina.  Un mundo que quiera «premiar» tiene que dar algo de
comer; `juego.py` lo hace con un convenio explícito.
"""
import json
import math
import os

import numpy as np

from ..genoma.entradas import SABORES
from ..genoma.salidas import MUSCULOS, SEGMENTOS
from .efectores import Boca, Musculos, Ojos, Organos
from .fisiologia import MedioInterno, REGION_DE_SEGMENTO, REGIONES_APOYO
from .nervios import Nervios
from .sentidos import Gusto, Interocepcion, Oido, Olfato, Piel, Propiocepcion, Vestibulo, Vista, parte_y_grupo

LADOS = ('I', 'D')
VERSION = 1

OBSERVACION = {
    'vista': "{'I': imagen, 'D': imagen} o {'imagen': imagen} para los dos ojos; opcionales 'campo' [h, v] en grados, "
             "'proyeccion' ('perspectiva' | 'angular'), 'mirada' ('recorte' | 'mundo'). Imagen: luminancia o RGB, "
             "0-1 o 0-255, como lista o como {'b64', 'forma', 'tipo'}",
    'oido': "{'I': {'onda': [...Pa], 'fs': Hz} | {'bandas_db': [12 niveles dB SPL]}, 'D': ...} y/o "
            "{'fuentes': [{'hz' | 'bandas_db', 'db', 'azimut', 'distancia'}]}",
    'olfato': "{odorante: concentración 0-1} para las dos fosas, o {'I': {...}, 'D': {...}}",
    'gusto': "{'dulce' | 'salado' | 'acido' | 'amargo' | 'umami' | sustancia: 0-1} directamente sobre la lengua",
    'boca': "{'alimento': {'sabores', 'olor', 'nutrientes', 'agua', 'sal', 'toxinas', 'patogenos', 'volumen', "
            "'temperatura'}}: lo que el mundo acerca a los labios en este tic",
    'tacto': "[{'parte', 'lado', 'u', 'v', 'radio', 'presion', 'temperatura', 'efusividad', 'deslizamiento', 'vibracion'}]; "
             "presión 0-1 inocua, > 1 duele; con 'efusividad' (W·s^½/m²·K: lana 60, madera 400, piedra 2000, hierro 14000, "
             "piel 1100) 'temperatura' es la del objeto y la piel nota la de contacto; 'deslizamiento' en cm/s (caricia)",
    'dolor': "[{'parte', 'lado', 'intensidad', 'u', 'v', 'radio'}]: estímulos nocivos directos",
    'temperatura_piel': "{región: °C} (p. ej. 'mano_D', 'cara_I'); lo que falte lo pone el medio interno",
    'articulaciones': "{'codo_D': {'angulo' -1..+1 (+ flexión), 'velocidad' 1/s, 'carga' -1..+1}} o {'codo_D': ángulo}",
    'cabeza': "{'giro': [guiñada, cabeceo, balanceo] rad/s, 'aceleracion': [adelante, izquierda, arriba] m/s² con gravedad}",
    'ambiente': "{'temperatura' °C, 'aire' 0-1, 'viento' factor de pérdida de calor (1 = aire quieto; más con viento o "
                "mojado, menos bajo una manta), 'ropa' 0-0,9 abrigo sobre la ropa ligera que el cuerpo ya supone: "
                "cuánto calor retiene en el tronco, las piernas y los pies (0 por omisión)}",
    'postura': "{'tipo': 'de_pie' | 'sentado' | 'tumbado', 'respaldo': bool}: cómo descansa el cuerpo (estar de pie cansa "
               "piernas y espalda; sentado y tumbado se recuperan)",
    'interocepcion': "{sensor: -1..+1} para imponer directamente un sensor visceral o humoral",
    'interno': "{variable: valor} para imponer variables del medio interno (glucosa, temperatura, agua, ...)",
    'sucesos': "[{'tipo': 'ingerir' | 'herir' | 'infectar' | 'envenenar', ...}]",
}
ACCION = {
    't_ms': 'tiempo de la red al terminar el tic',
    'musculos': 'activación 0-1 de cada músculo (40 del cuerpo y los de ojos, cara, boca, cuello y diafragma)',
    'articulaciones': "{'codo_D': {'par' -1..+1 (flexor - extensor, ya con la fuerza disponible), 'rigidez', 'angulo'}}",
    'ojos': "{'I': {'azimut', 'elevacion' (grados), 'parpado' 0-1, 'pupila' mm}, 'D': ...}",
    'boca': "{'mandibula' 0-1, 'mordida', 'lengua' -1..+1, 'voz' 0-1, 'con_bocado', 'tragado'}",
    'cabeza': "{'giro' (+ derecha), 'cabeceo' (+ arriba), 'ladeo' (+ izquierda)} en -1..+1",
    'respiracion': "{'diafragma' 0-1, 'ventilacion' relativa al reposo}",
    'organos': 'nivel de cada salida autónoma y hormonal relativo a su reposo (1 = tono basal)',
    'interno': 'estado del medio interno: energía, agua, temperatura, respiración, circulación, cansancio, '
               'enfermedad, dolor, hormonas (solo con fisiología)',
    'sentidos': 'resumen de lo que acaba de entrar: luz por ojo, dolor medio de los nociceptores, caricia (fibras C)',
    'animo': 'lectura para registrar (no es un canal de recompensa): tasas medias en Hz de la dopamina del ATV, la '
             'habénula lateral, la necesidad social, la compañía, las fibras C táctiles, la amígdala central, el '
             'parabraquial, CRH y oxitocina; niveles de DA en el accumbens, opioides, oxitocina, CRF, cortisol, NA y 5-HT '
             '(1 = tónico)',
}


class Animo:
    """Lee de la red lo que hace falta para seguir su estado afectivo desde fuera: tasas medias de
    unos núcleos (media móvil de un segundo) y niveles de neuromoduladores.  Es solo una lectura
    para registrar y analizar; un mundo no debe usarla para premiar (no hay canal de recompensa)."""
    POBLACIONES = (('dopamina', 'gb.vta.*.DA'), ('habenula', 'epi.habenula.*.lateral'),
                   ('necesidad_social', 'hpt.mpo.*.social'), ('compania', 'hpt.mpo.*.compania'),
                   ('tacto_afectivo', 'ent.tacto_afectivo.*'), ('amigdala_central', 'amg.cem.*.GABA'),
                   ('parabraquial', 'pon.pb.*.glu'), ('crh', 'sal.endo.*.CRH'), ('oxitocina_pvn', 'sal.endo.*.oxitocina'))
    QUIMICA = (('DA_accumbens', 'DA', 'accumbens'), ('OPI', 'OPI', None), ('OXT', 'OXT', None), ('CRF', 'CRF', None),
               ('CORT', 'CORT', None), ('NA', 'NA', None), ('5HT', '5HT', None))
    TAU_MS = 1000.0

    def __init__(self, cerebro):
        self.c = cerebro
        r = cerebro.red
        self.pobs = []
        for nombre, patron in self.POBLACIONES:
            ids = cerebro.ids(patron)
            if len(ids):
                self.pobs.append((nombre, ids, float(r.pop_n[ids].sum())))
        self.prev = r.pop_cuenta.copy()
        self.hz = {nombre: None for nombre, _, _ in self.pobs}

    def paso(self, dt_ms):
        cu = self.c.red.pop_cuenta
        d = cu - self.prev
        self.prev = cu.copy()
        k = 1.0 - math.exp(-dt_ms / self.TAU_MS)
        for nombre, ids, n in self.pobs:
            hz = max(0.0, float(d[ids].sum())) / (max(1.0, n) * dt_ms * 1e-3)     # tras cargar un estado la cuenta vuelve atrás
            antes = self.hz[nombre]
            self.hz[nombre] = hz if antes is None else antes + k * (hz - antes)

    def leer(self):
        out = {n: round(v, 3) for n, v in self.hz.items() if v is not None}
        for nombre, s, region in self.QUIMICA:
            try:
                v = self.c.q.nivel(s, region)
            except KeyError:
                continue
            if v == v:
                out[nombre] = round(v, 4)
        return out


class Esqueleto:
    """Articulaciones sin masa para los mundos que no simulan un cuerpo: cada una se va
    al ángulo de equilibrio que fija el par neto de sus dos músculos."""
    GANANCIA, TAU = 2.5, 150.0

    def __init__(self):
        self.q = {lado: np.zeros(len(SEGMENTOS)) for lado in LADOS}       # -1 extensión ... +1 flexión
        self.w = {lado: np.zeros(len(SEGMENTOS)) for lado in LADOS}
        self.carga = {lado: np.zeros(len(SEGMENTOS)) for lado in LADOS}
        self.externo = {lado: np.zeros(len(SEGMENTOS), bool) for lado in LADOS}

    def paso(self, par, dt_ms):
        k = 1.0 - math.exp(-dt_ms / self.TAU)
        for lado in LADOS:
            obj = np.clip(self.GANANCIA * par[lado], -1.0, 1.0)
            nuevo = np.where(self.externo[lado], self.q[lado], self.q[lado] + k * (obj - self.q[lado]))
            self.w[lado] = np.where(self.externo[lado], self.w[lado], (nuevo - self.q[lado]) / (dt_ms * 1e-3))
            self.q[lado] = nuevo

    def imponer(self, articulaciones):
        """Ángulos que da el mundo en este tic: sustituyen a los del esqueleto propio (las
        articulaciones que no dé siguen a los músculos desde donde estaban)."""
        for lado in LADOS:
            self.externo[lado][:] = False
            self.carga[lado][:] = 0.0
        for nombre, v in (articulaciones or {}).items():
            seg, lado = nombre.rsplit('_', 1)
            s = SEGMENTOS.index(seg)
            self.externo[lado][s] = True
            if isinstance(v, dict):
                self.q[lado][s] = float(v.get('angulo', self.q[lado][s]))
                self.w[lado][s] = float(v.get('velocidad', 0.0))
                self.carga[lado][s] = float(v.get('carga', 0.0))
            else:
                self.q[lado][s], self.w[lado][s] = float(v), 0.0


class Cuerpo:
    """El cuerpo de un `Cerebro`: todo lo que hay entre la red y el mundo.

    cerebro      un `Cerebro` adulto (mejor vivo: con plasticidad y homeostasis)
    dt_ms        duración por omisión de un tic (múltiplo de 10)
    fisiologia   False = sin medio interno (los sensores internos quedan en reposo)
    compresion   segundos del cuerpo por segundo simulado para los procesos lentos
    vista, oido  parámetros de `sentidos.Vista` y `sentidos.Oido`
    olores       {odorante: [16 afinidades]};  sabores: {sustancia: {cualidad: peso}}
    detalle      'completo' | 'minimo' (sin la lista de músculos ni el medio interno en cada acción)
    deglucion    'refleja' (lo que entra en la boca se traga solo) | 'voluntaria' (lo traga la red al contraer la faringe)
    """

    def __init__(self, cerebro, dt_ms=20, fisiologia=True, compresion=60.0, vista=None, oido=None, olores=None,
                 sabores=None, detalle='completo', deglucion='refleja'):
        self.c = cerebro
        # el recambio de sinapsis del adulto es un proceso lento más: va con el reloj del cuerpo
        cerebro.compresion_lenta = float(compresion)
        self.dt_ms = int(dt_ms)
        self.detalle = detalle
        self.N = Nervios(cerebro)
        self.vista = Vista(self.N, **(vista or {}))
        self.oido = Oido(self.N, **(oido or {}))
        self.olfato = Olfato(self.N, tabla=olores)
        self.gusto = Gusto(self.N, tabla=sabores)
        self.piel = Piel(self.N)
        self.propio = Propiocepcion(self.N, SEGMENTOS)
        self.vestibulo = Vestibulo(self.N)
        self.intero = Interocepcion(self.N)
        self.musculos = Musculos(self.N)
        self.organos = Organos(self.N)
        self.ojos = Ojos()
        self.boca = Boca(deglucion)
        self.esqueleto = Esqueleto()
        self.medio = MedioInterno(compresion, tono=self.musculos.tono) if fisiologia else None
        self._diafragma = [self.musculos.idx[f'diafragma_{lado}'] for lado in LADOS]
        self.animo = Animo(cerebro)
        self._presiones = {}
        self.pasos = 0
        self.resumen = {}
        self.vista_obs = None           # la última imagen que llegó a los ojos (para el panel)
        self.N.reposo()

    # ================================================================== un tic
    def paso(self, obs=None, dt_ms=None):
        obs = obs or {}
        dt = int(dt_ms or self.dt_ms)
        if dt < 10 or dt % 10:
            raise ValueError('dt_ms tiene que ser un múltiplo de 10 (el ciclo de la red)')
        raros = [k for k in obs if k not in OBSERVACION]
        if raros:
            raise KeyError(f'campo de observación desconocido: {", ".join(raros)} (los válidos están en el manifiesto)')
        m = self.medio
        if m is not None:
            for s in obs.get('sucesos', ()):
                self._suceso(s)
            if 'interno' in obs:
                m.fijar(obs['interno'])
            if 'postura' in obs:
                m.fijar_postura(obs['postura'])
        alimento = (obs.get('boca') or {}).get('alimento')
        # ---- 1. el mundo actúa sobre los órganos de los sentidos
        self._ver(obs.get('vista'), dt)
        self._oir(obs.get('oido') or {}, dt)
        self._oler(obs.get('olfato'), alimento, dt)
        self._saborear(obs.get('gusto'), alimento, dt)
        self._tocar(obs, alimento, dt)
        self._moverse(obs.get('articulaciones'))
        self.vestibulo.sentir(**(obs.get('cabeza') or {}))
        senales = m.senales() if m is not None else {}
        senales.update(obs.get('interocepcion') or {})
        self.intero.sentir(senales)
        # ---- 2. el cerebro vive el tic
        self.c.avanzar(dt)
        self.animo.paso(dt)
        # ---- 3. lo que ordena: músculos, ojos, boca, glándulas
        espigas = self.N.leer()
        self.musculos.paso(espigas, dt)
        self.organos.paso(espigas, dt)
        self.ojos.paso(self.musculos, dt)
        tragado = self.boca.paso(self.musculos, dt, alimento)
        capacidad = m.capacidad() if m is not None else None
        act = {lado: self.musculos.act[self.musculos.cuerpo[lado]] for lado in LADOS}
        fuerza = {lado: act[lado] * (capacidad[lado] if capacidad else 1.0) for lado in LADOS}
        self.esqueleto.paso({lado: fuerza[lado][0::2] - fuerza[lado][1::2] for lado in LADOS}, dt)
        # ---- 4. el cuerpo por dentro
        if m is not None:
            if tragado:
                m.ingerir(tragado)
            diafragma = float(np.mean(self.musculos.hz[self._diafragma] / self.musculos.reposo[self._diafragma]))
            m.paso(dt, self.organos, act, diafragma, obs.get('ambiente'), self._presiones)
            self.c.q.inyectar('ADO', m.adenosina_extra())
        self.pasos += 1
        return self.accion(fuerza, tragado)

    # ------------------------------------------------------------------ sentidos
    def _ver(self, v, dt):
        if v:
            self.vista_obs = v
        com = {k: v[k] for k in ('campo', 'proyeccion', 'mirada') if v and k in v}
        luz = {}
        for lado in LADOS:
            img = None if not v else v.get(lado, v.get('imagen'))
            e = self.ojos.estado[lado]
            pupila = self.medio.pupila[lado] if self.medio is not None else 4.0
            luz[lado] = self.vista.ver(lado, img, dt, azimut=e['azimut'], elevacion=e['elevacion'],
                                       parpado=e['parpado'], pupila=pupila, **com)
        self.resumen['luz'] = luz

    def _oir(self, o, dt):
        nivel = self.oido.desde_fuentes(o['fuentes']) if o.get('fuentes') else {lado: None for lado in LADOS}
        comun = o if ('onda' in o or 'bandas_db' in o) else None
        for lado in LADOS:
            x = o.get(lado, comun)
            if x:
                L = (self.oido.espectro(lado, x['onda'], x.get('fs', 16000)) if 'onda' in x
                     else np.asarray(x['bandas_db'], np.float64))
                nivel[lado] = L if nivel[lado] is None else 10.0 * np.log10(10.0 ** (L / 10.0) + 10.0 ** (nivel[lado] / 10.0))
            if self.boca.voz > 0.05:                     # el cuerpo oye su propia voz (bandas de 150 a 600 Hz)
                propia = np.where((self.oido.centros > 150.0) & (self.oido.centros < 600.0), 50.0 + 30.0 * self.boca.voz, -40.0)
                nivel[lado] = propia if nivel[lado] is None else 10.0 * np.log10(
                    10.0 ** (propia / 10.0) + 10.0 ** (nivel[lado] / 10.0))
            self.oido.oir(lado, dt, bandas_db=nivel[lado])

    def _oler(self, o, alimento, dt):
        flujo = 1.0 if self.medio is None else 0.4 + 0.6 * min(1.0, self.medio.ventilacion)
        cerca = self.boca.contenido or alimento
        olor = (cerca or {}).get('olor')
        if isinstance(olor, str):
            olor = {olor: 0.6}
        por_lado = bool(o) and any(lado in o for lado in LADOS)
        for lado in LADOS:
            x = dict((o.get(lado) or {}) if por_lado else (o or {}))
            for k, v in (olor or {}).items():
                x[k] = x.get(k, 0.0) + v
            self.olfato.oler(lado, dt, x, flujo)

    def _saborear(self, g, alimento, dt):
        en_lengua = self.boca.contenido or (
            alimento if alimento and (self.boca.lengua > 0.2 or self.boca.apertura > 0.3) else None)
        por_lado = bool(g) and any(lado in g for lado in LADOS)
        for lado in LADOS:
            s = dict((g.get(lado) or {}) if por_lado else (g or {}))
            for k, v in ((en_lengua or {}).get('sabores') or {}).items():
                s[k] = s.get(k, 0.0) + v
            self.gusto.saborear(lado, dt, s)

    def _tocar(self, obs, alimento, dt):
        m = self.medio
        contactos = list(obs.get('tacto') or ())
        # presión de los apoyos por región (la que, sostenida sobre lo duro, acaba molestando)
        pres = {}
        for c in contactos:
            zona, grupo = parte_y_grupo(c['parte'])
            if zona == 'cuerpo' and grupo in REGIONES_APOYO:
                for lado in (LADOS if c.get('lado') in (None, 'ambos') else (c['lado'],)):
                    k = f'{grupo}_{lado}'
                    pres[k] = max(pres.get(k, 0.0), float(c.get('presion', 0.5)))
        self._presiones = pres
        cosa = self.boca.contenido or alimento
        if cosa:                                         # lo que roza los labios o está en la boca se nota
            contactos.append(dict(parte='V3_mandibular', lado='ambos', radio=0.4, presion=0.3,
                                  temperatura=cosa.get('temperatura')))
        temp = m.temperatura_piel() if m is not None else {}
        temp.update(obs.get('temperatura_piel') or {})
        self.resumen['dolor'] = round(self.piel.sentir(
            dt, contactos, temp, obs.get('dolor') or (), m.dolor_sordo() if m is not None else None,
            m.sensibilizacion() if m is not None else 0.0), 4)
        self.resumen['caricia'] = round(self.piel.ultimo_ct, 4)

    def _moverse(self, articulaciones):
        e = self.esqueleto
        e.imponer(articulaciones)
        cap = self.medio.capacidad() if self.medio is not None else None
        fuerza = {}
        for lado in LADOS:
            f = self.musculos.act[self.musculos.cuerpo[lado]] * (cap[lado] if cap else 1.0)
            f = f.copy()
            f[0::2] += np.maximum(e.carga[lado], 0.0)    # una carga que extiende la soportan los flexores
            f[1::2] += np.maximum(-e.carga[lado], 0.0)
            fuerza[lado] = f
        self.propio.sentir(e.q, e.w, fuerza, self.boca.apertura, self.boca.v_apertura)

    def _suceso(self, s):
        m, tipo = self.medio, s.get('tipo')
        if tipo == 'ingerir':
            m.ingerir(s.get('alimento', s))
        elif tipo == 'herir':
            m.herir(s['region'], s.get('cantidad', 0.3), s.get('sangrado', 0.0), s.get('infecta', 0.0))
        elif tipo == 'infectar':
            m.infectar(s.get('dosis', 0.05))
        elif tipo == 'envenenar':
            m.envenenar(s.get('dosis', 0.3))
        else:
            raise KeyError(f'suceso desconocido: {tipo}')

    # ------------------------------------------------------------------ acción
    def accion(self, fuerza=None, tragado=None):
        mu = self.musculos
        if fuerza is None:
            fuerza = {lado: mu.act[mu.cuerpo[lado]] for lado in LADOS}
        art = {}
        for lado in LADOS:
            f = fuerza[lado]
            for s, seg in enumerate(SEGMENTOS):
                art[f'{seg}_{lado}'] = dict(par=round(float(f[2 * s] - f[2 * s + 1]), 4),
                                            rigidez=round(float(f[2 * s] + f[2 * s + 1]), 4),
                                            angulo=round(float(self.esqueleto.q[lado][s]), 4))
        ojos = {}
        for lado, e in self.ojos.estado.items():
            ojos[lado] = dict(azimut=round(e['azimut'], 2), elevacion=round(e['elevacion'], 2), parpado=round(e['parpado'], 3),
                              pupila=round(self.medio.pupila[lado], 2) if self.medio is not None else 4.0)
        boca = self.boca.estado(mu)
        boca['tragado'] = bool(tragado)
        lad = (mu['cuello_flexor_I'] + mu['cuello_extensor_I'] + mu['trapecio_I']
               - mu['cuello_flexor_D'] - mu['cuello_extensor_D'] - mu['trapecio_D']) / 3.0
        cabeza = dict(giro=round(float(np.clip(2.0 * (mu['esternocleidomastoideo_I'] - mu['esternocleidomastoideo_D']), -1, 1)), 4),
                      cabeceo=round(float(np.clip(2.0 * (mu.par('cuello_extensor') - mu.par('cuello_flexor')), -1, 1)), 4),
                      ladeo=round(float(np.clip(2.0 * lad, -1, 1)), 4))
        a = dict(t_ms=int(self.c.t), articulaciones=art, ojos=ojos, boca=boca, cabeza=cabeza,
                 respiracion=dict(diafragma=round(mu.par('diafragma'), 4),
                                  ventilacion=round(self.medio.ventilacion, 3) if self.medio is not None else None),
                 sentidos=dict(self.resumen), animo=self.animo.leer())
        if self.detalle == 'completo':
            a['musculos'] = mu.como_dict()
            a['organos'] = self.organos.como_dict()
            if self.medio is not None:
                a['interno'] = self.medio.estado()
        elif self.medio is not None:
            e = self.medio
            a['interno'] = dict(vivo=e.vivo, salud=round(e.salud, 3), hambre=round(e.grelina, 3),
                                cansancio=round(e.cansancio(), 3), malestar=round(e.malestar, 3),
                                temperatura=round(e.temperatura, 2), sucesos=list(e.sucesos),
                                piernas=round(e.fatiga_postural['piernas'], 3),
                                espalda=round(e.fatiga_postural['espalda'], 3),
                                piel=round(float(np.mean(list(e.temperatura_piel().values()))), 2))
        return a

    # ------------------------------------------------------------------ descripción y persistencia
    def manifiesto(self):
        v = self.vista.descripcion()
        return dict(
            interfaz='cerebro', version=VERSION, tic_ms=self.dt_ms, ciclo_ms=10,
            red=dict(neuronas=int(self.c.red.N), escala=float(self.c.red.escala),
                     receptoras=self.N.n_receptoras, efectoras=self.N.n_efectoras),
            fisiologia=self.medio is not None, compresion=self.medio.K if self.medio is not None else None,
            sentidos=dict(
                vista=v, oido=self.oido.descripcion(),
                olfato=dict(clases=len(self.olfato.haz['I'].orden), receptoras_por_clase=self.olfato.haz['I'].alto),
                gusto=dict(cualidades=list(SABORES), fibras_por_cualidad=self.gusto.haz['I'].alto),
                piel=self.piel.descripcion(), propiocepcion=dict(segmentos=list(SEGMENTOS), musculos=list(MUSCULOS)),
                vestibulo=list(self.vestibulo.haz['I'].orden), interocepcion=self.intero.canales()),
            efectores=dict(musculos=list(self.musculos.nombres),
                           motoneuronas_por_musculo=int(self.musculos.neuronas[self.musculos.cuerpo['I'][0]]),
                           articulaciones=[f'{s}_{lado}' for lado in LADOS for s in SEGMENTOS],
                           region_de_cada_segmento=dict(zip(SEGMENTOS, REGION_DE_SEGMENTO)),
                           organos=list(self.organos.de)),
            observacion=OBSERVACION, accion=ACCION)

    def guardar(self, carpeta):
        """Guarda el cerebro (con todo lo aprendido) y el estado del cuerpo."""
        os.makedirs(carpeta, exist_ok=True)
        self.c.guardar(carpeta)
        e = dict(pasos=self.pasos, ojos=self.ojos.estado,
                 esqueleto={lado: self.esqueleto.q[lado].tolist() for lado in LADOS})
        if self.medio is not None:
            e['medio'] = {k: v for k, v in vars(self.medio).items() if k != 'fatiga'}
            e['fatiga'] = {lado: f.tolist() for lado, f in self.medio.fatiga.items()}
        with open(os.path.join(carpeta, 'cuerpo.json'), 'w', encoding='utf-8') as f:
            json.dump(e, f, ensure_ascii=False, indent=1)

    def cargar(self, carpeta, cerebro=True):
        """Recupera lo guardado.  `cerebro=False`: solo el cuerpo (el cerebro ya se cargó de esa carpeta)."""
        if cerebro:
            self.c.cargar(carpeta)
        self.N.sincronizar()
        ruta = os.path.join(carpeta, 'cuerpo.json')
        if not os.path.exists(ruta):
            return
        with open(ruta, encoding='utf-8') as f:
            e = json.load(f)
        self.pasos = e.get('pasos', 0)
        self.ojos.estado = e.get('ojos', self.ojos.estado)
        for lado, q in e.get('esqueleto', {}).items():
            self.esqueleto.q[lado] = np.array(q)
        if self.medio is not None and 'medio' in e:
            vars(self.medio).update(e['medio'])
            self.medio.fatiga = {lado: np.array(f) for lado, f in e['fatiga'].items()}
