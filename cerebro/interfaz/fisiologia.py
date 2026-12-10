# -*- coding: utf-8 -*-
"""
El MEDIO INTERNO: las funciones corporales que el cerebro regula y siente.

El encéfalo no vive en el vacío: gobierna un cuerpo que gasta energía, pierde
agua, se calienta, se cansa, se lesiona y enferma, y recibe de él las señales
con las que decide (hambre, sed, calor, ahogo, náusea, dolor).  Este módulo es
ese cuerpo por dentro, reducido a lo mínimo que hace falta para CERRAR los
bucles que la red ya trae cableados:

    órdenes de la red                      variable                 sensor que vuelve a la red
    -------------------------------------  -----------------------  ------------------------------
    frénico (diafragma)                    CO2 y oxígeno            CO2_pH, quimiorreceptores_O2
    vago cardíaco, simpático, adrenalina   corazón y presión        barorreceptores
    vasopresina                            agua y osmolaridad       osmolaridad, angiotensina
    vago dorsal (motilidad)                digestión, glucosa       distensión, glucosa, grelina, leptina
    simpático (termogénesis, vasos, sudor) temperatura central      temperatura_central, calor y frío
    Edinger-Westphal / simpático           pupila                   luz en la retina (ipRGC)
    CRH, TRH, pineal, médula adrenal       cortisol, tiroides...    (efectos sobre lo anterior)
    músculos                               fatiga, calor, gasto     dolor muscular, propiocepción

y para añadir lo que no depende de ninguna orden: el cansancio, las heridas y
su dolor, la intoxicación, la infección y la fiebre.

POSTURA Y APOYO (si el mundo dice cómo descansa el cuerpo, `postura`).  Estar de
pie carga las piernas y la espalda aunque no se mueva nada: esa fatiga postural
sube en horas del cuerpo y duele cuando pasa de un umbral; sentado se recuperan
las piernas, y la espalda solo si hay respaldo; tumbado se recupera todo más
deprisa.  Una presión sostenida sobre una superficie dura (sentarse en piedra)
acaba molestando; sobre una blanda no.  El viento y la humedad enfrían la piel
(la temperatura de la piel sale del equilibrio entre el calor que trae la sangre
y el que se lleva el aire).  El balance de calor supone un cuerpo con ropa
ligera: en reposo y con aire quieto está en equilibrio hacia 22 °C.  El abrigo de
más (`ropa` del ambiente) abriga lo que tapa, el tronco, las piernas y los pies, y
no la cara ni las manos.  Todo con constantes elegidas.

DOS RELOJES.  Lo que va al paso de la actividad nerviosa (respiración, corazón,
pupila, fatiga muscular) corre en tiempo simulado.  Lo lento (energía, agua,
temperatura, infección, curación) corre `compresion` veces más deprisa: con el
valor por omisión, 60, un segundo simulado es un minuto del cuerpo y un día
dura 24 minutos simulados.  La red hace algo parecido con su química lenta (la
adenosina y el cortisol tienen constantes de 20 y 15 s).  Con 600 un día dura
144 s: útil para ver una enfermedad entera, pero el cuerpo pasa sed en minutos.

TODO ES PARÁMETRO DEL MODELO.  La base de conocimiento describe el encéfalo, no
la fisiología de los órganos: las magnitudes de este módulo son valores
elegidos, en unidades normalizadas (1 = normal), para que los bucles tengan el
signo y la escala de tiempo correctos.  No es un modelo clínico.
"""
import math

import numpy as np

LADOS = ('I', 'D')
# región del cuerpo de cada segmento (la misma topografía que la propiocepción)
REGION_DE_SEGMENTO = ['pie', 'pie', 'pierna', 'pierna', 'tronco', 'tronco', 'brazo', 'brazo', 'mano', 'mano']
REGIONES_CUERPO = ['pie', 'pierna', 'tronco', 'brazo', 'mano']
# fracción de la superficie de la piel de cada parte (regla de los nueves, redondeada) y lo que tapa el
# abrigo de más (`ropa`), sobre la ropa ligera que el balance de calor ya supone
AREA_PIEL = dict(cara=0.07, brazo=0.13, mano=0.05, tronco=0.35, pierna=0.33, pie=0.07)
CUBIERTAS = ('tronco', 'pierna', 'pie')
REGIONES_CARA = ['V1_oftalmica', 'V2_maxilar', 'V3_mandibular']
REGIONES_APOYO = ['pierna', 'tronco', 'brazo']             # donde molesta una presión sostenida (no pies ni manos)
POSTURAS = ('de_pie', 'sentado', 'tumbado')


def _hacia(valor, objetivo, t, tau):
    return valor + (objetivo - valor) * (1.0 - math.exp(-t / tau))


def _acota(x, a, b):
    return a if x < a else (b if x > b else float(x))


class MedioInterno:
    R_MAX = 480.0        # reservas de energía llenas, en horas de metabolismo basal (veinte días)
    C_GLUC = 1.5         # horas de metabolismo basal que caben en una unidad de glucosa en sangre
    T_FATIGA, T_RECUPERA = 30.0, 60.0        # s simulados: un músculo a tope se agota / se recupera
    UMBRAL_TERMO, UMBRAL_SUDOR = 1.25, 1.3   # nivel simpático (1 = tono) a partir del cual hay termogénesis / sudor

    def __init__(self, compresion=60.0, tono=0.08):
        self.K = float(compresion)
        self.tono = float(tono)                           # activación muscular de reposo (no cansa)
        self.t_cuerpo = 0.0                               # horas transcurridas del cuerpo
        # ---- rápidas (tiempo simulado)
        self.ventilacion = 1.0
        self.co2, self.o2 = 1.0, 0.98
        self.fc, self.presion = 1.0, 1.0
        self.pupila = {lado: 4.0 for lado in LADOS}       # mm
        self.adrenalina = self.vasoconstriccion = 1.0
        self.sudor = self.lagrimas = 0.0
        self.saliva = 1.0
        self.fatiga = {lado: np.zeros(20) for lado in LADOS}
        self.trabajo = 0.0
        # ---- lentas (tiempo del cuerpo)
        self.estomago = dict(volumen=0.1, nutrientes=0.0, agua=0.0, sal=0.0, toxinas=0.0, patogenos=0.0)
        self.glucosa, self.reservas = 0.9, 0.6 * self.R_MAX
        self.grelina, self.leptina = 0.4, 0.6
        self.agua, self.sal, self.sangre, self.sangrado = 1.0, 0.0, 1.0, 0.0
        self.temperatura, self.ambiente = 37.0, 22.0
        self.cortisol = self.tiroides = self.vasopresina = self.melatonina = 1.0
        self.infeccion, self.inmunidad, self.pirogenos, self.toxinas = 0.0, 0.02, 0.0, 0.0
        self.dano = {f'{p}_{lado}': 0.0 for lado in LADOS for p in REGIONES_CUERPO + REGIONES_CARA}
        self.vejiga = 0.2
        self.salud, self.vivo = 1.0, True
        self.malestar = self.nausea = 0.0
        self.metabolismo = 1.0
        self.viento = 1.0                                 # factor de pérdida de calor por el aire (1 = aire quieto)
        self.ropa = 0.0                                   # fracción del calor que el abrigo de más retiene en lo que tapa
        # ---- postura y apoyo (tiempo del cuerpo); sin `postura` del mundo no cambian
        self.postura, self.respaldo = None, False
        self.fatiga_postural = dict(piernas=0.0, espalda=0.0)
        self.apoyo = {f'{p}_{lado}': 0.0 for lado in LADOS for p in REGIONES_APOYO}   # presión sostenida (0-1)
        self.sucesos = []                                 # lo ocurrido en el último tic
        self._nuevos = []                                 # lo que el mundo hizo desde entonces

    # ------------------------------------------------------------------ sucesos del mundo
    def ingerir(self, alimento):
        """Algo llega al estómago: {'nutrientes' (horas de metabolismo basal), 'agua' (fracción del
        agua corporal), 'sal', 'toxinas' (0-1), 'patogenos' (0-1), 'volumen' (fracción del estómago)}."""
        e = self.estomago
        for k in ('nutrientes', 'agua', 'sal', 'toxinas', 'patogenos'):
            e[k] += float(alimento.get(k, 0.0))
        e['volumen'] = min(1.5, e['volumen'] + float(alimento.get('volumen', 0.1)))
        self._nuevos.append('ingesta')

    def herir(self, region, cantidad, sangrado=0.0, infecta=0.0):
        """Lesión de una región ('mano_D', 'V2_maxilar_I', ...): daño 0-1 que duele hasta curarse."""
        self.dano[region] = min(1.0, self.dano[region] + float(cantidad))
        self.sangrado += float(sangrado)
        self.infeccion = min(1.0, self.infeccion + float(infecta))
        self._nuevos.append(f'herida:{region}')

    def infectar(self, dosis=0.05):
        self.infeccion = min(1.0, self.infeccion + float(dosis))
        self._nuevos.append('infeccion')

    def envenenar(self, dosis=0.3):
        self.toxinas = min(1.0, self.toxinas + float(dosis))
        self._nuevos.append('intoxicacion')

    def reanimar(self):
        """Devuelve el medio interno a su estado inicial (lo decide el mundo: una nueva vida del cuerpo).
        El cerebro no se toca: conserva todo lo aprendido."""
        self.__init__(self.K, self.tono)
        self._nuevos.append('reanimado')

    def fijar_postura(self, postura):
        """El mundo dice cómo descansa el cuerpo: {'tipo': 'de_pie' | 'sentado' | 'tumbado', 'respaldo': bool}."""
        tipo = (postura or {}).get('tipo')
        if tipo is not None and tipo not in POSTURAS:
            raise KeyError(f'postura desconocida: {tipo} (válidas: {", ".join(POSTURAS)})')
        self.postura = tipo
        self.respaldo = bool((postura or {}).get('respaldo', False))

    def fijar(self, valores):
        """El mundo impone variables del medio interno ({'glucosa': 0.6, 'temperatura': 39, ...})."""
        for k, v in valores.items():
            if k in self.dano:
                self.dano[k] = float(v)
            elif k == 'estomago':
                self.estomago.update(v)
            elif k == 'pupila':
                self.pupila = {lado: float(v) for lado in LADOS}
            elif isinstance(getattr(self, k, None), float):
                setattr(self, k, float(v))
            else:
                raise KeyError(f'variable del medio interno desconocida: {k}')

    # ------------------------------------------------------------------ dinámica
    def paso(self, dt_ms, org, activacion, diafragma=1.0, ambiente=None, presiones=None):
        """Avanza el cuerpo un tic.

        org          niveles de los órganos (`efectores.Organos`), relativos al reposo
        activacion   {lado: activación de los 20 músculos}
        diafragma    descarga del nervio frénico relativa a su reposo
        ambiente     {'temperatura' °C, 'aire' 0-1 (oxígeno disponible), 'viento' factor de pérdida de calor,
                      'ropa' 0-0,9: cuánto calor retiene el abrigo que se lleve sobre la ropa ligera que ya
                      supone el modelo, en lo que tapa (tronco, piernas y pies)}
        presiones    {región: presión 0-1} de los apoyos de este tic (piernas, tronco, brazos)"""
        amb = ambiente or {}
        dt = dt_ms * 1e-3
        h = dt * self.K / 3600.0
        self.t_cuerpo += h
        self.sucesos, self._nuevos = self._nuevos, []
        self.ambiente = float(amb.get('temperatura', self.ambiente))
        self.viento = float(amb.get('viento', 1.0))
        self.ropa = _acota(float(amb.get('ropa', 0.0)), 0.0, 0.9)
        T = self.temperatura

        # ---- postura (tiempo del cuerpo): estar de pie cansa piernas y espalda; sentarse y tumbarse descansan
        fp = self.fatiga_postural
        if self.postura == 'de_pie':
            fp['piernas'] += h * 0.20 * (1.0 - fp['piernas'])
            fp['espalda'] += h * 0.12 * (1.0 - fp['espalda'])
        elif self.postura == 'sentado':
            fp['piernas'] -= h * fp['piernas'] / 0.75
            if self.respaldo:
                fp['espalda'] -= h * fp['espalda'] / 0.75
            else:
                fp['espalda'] += h * (0.04 * (1.0 - fp['espalda']) - fp['espalda'] / 2.0)
        elif self.postura == 'tumbado':
            fp['piernas'] -= h * fp['piernas'] / 0.5
            fp['espalda'] -= h * fp['espalda'] / 0.5
        for k in fp:
            fp[k] = _acota(fp[k], 0.0, 1.0)
        # ---- presión sostenida sobre los apoyos: una superficie dura acaba molestando
        pres = presiones or {}
        for k in self.apoyo:
            p = float(pres.get(k, 0.0))
            x = self.apoyo[k]
            x = x + h * (p - 0.4) / 0.4 * (1.0 - x) if p > 0.4 else x - h * x / 0.3
            self.apoyo[k] = _acota(x, 0.0, 1.0)

        # ---- músculos: trabajo y fatiga (tiempo simulado)
        trabajo = 0.0
        for lado in LADOS:
            exceso = np.maximum(np.asarray(activacion[lado]) - self.tono, 0.0)
            f = self.fatiga[lado]
            f += dt * (exceso * (1.0 - f) / self.T_FATIGA - f / self.T_RECUPERA)
            np.clip(f, 0.0, 1.0, out=f)
            # el gasto cuenta solo la contracción que supera con holgura el tono y sus sacudidas sueltas
            trabajo += max(0.0, float(np.asarray(activacion[lado]).mean()) - 1.5 * self.tono) / 2.0
        self.trabajo = trabajo

        # ---- ejes hormonales
        self.cortisol = _hacia(self.cortisol, org['CRH'], dt, 15.0)
        self.adrenalina = _hacia(self.adrenalina, org['medula_adrenal'], dt, 5.0)
        self.vasopresina = _hacia(self.vasopresina, org['vasopresina'], dt, 5.0)
        self.tiroides = _hacia(self.tiroides, _acota(org['TRH'], 0.3, 2.5), h, 6.0)
        self.melatonina = org['pineal']

        # ---- metabolismo (relativo al basal)
        # termogénesis y sudor tienen umbral: el tono simpático de reposo, con sus altibajos, no calienta ni moja
        termo = _acota(2.0 * (org['termogenesis'] - self.UMBRAL_TERMO), 0.0, 2.0)
        basal = (0.85 + 0.15 * self.tiroides) * (1.0 + 0.03 * (T - 37.0))
        M = self.metabolismo = basal + 12.0 * trabajo + 1.5 * termo

        # ---- respiración y gases
        self.ventilacion = _hacia(self.ventilacion, diafragma, dt, 2.0)
        vef = self.ventilacion * float(amb.get('aire', 1.0))
        self.co2 = _acota(self.co2 + dt / 15.0 * (M - vef * self.co2), 0.3, 3.0)
        self.o2 = _hacia(self.o2, 0.98 - 0.6 * _acota(1.0 - vef / max(M, 0.5), 0.0, 1.0) ** 1.5, dt, 20.0)

        # ---- corazón y presión
        fc = (1.0 + 0.6 * (org['cardioacelerador'] - 1.0) - 0.35 * (org['vago_cardiaco'] - 1.0)
              + 0.3 * (self.adrenalina - 1.0) + 0.07 * (T - 37.0))
        self.fc = _hacia(self.fc, _acota(fc, 0.4, 3.0), dt, 2.0)
        volemia = self.volemia()
        self.vasoconstriccion = org['vasoconstriccion']
        resistencia = _acota(1.0 + 0.4 * (self.vasoconstriccion - 1.0), 0.5, 2.0)
        self.presion = _hacia(self.presion, _acota(self.fc ** 0.6 * resistencia * volemia ** 2, 0.2, 2.5), dt, 3.0)

        # ---- pupila y glándulas
        for lado in LADOS:
            d = (4.0 - 1.2 * (org.de_lado('constriccion_pupilar', lado) - 1.0)
                 + 1.0 * (org.de_lado('dilatacion_pupilar', lado) - 1.0))
            self.pupila[lado] = _hacia(self.pupila[lado], _acota(d, 2.0, 8.0), dt, 0.3)
        self.sudor = _hacia(self.sudor, _acota(org['sudoracion'] - self.UMBRAL_SUDOR, 0.0, 1.0), dt, 3.0)
        self.lagrimas = _acota(0.5 * (org['lagrimal'] - 1.0), 0.0, 1.0)
        self.saliva = 0.5 * (org['salival_submandibular'] + org['salival_parotida'])

        # ---- digestión: el estómago se vacía (más deprisa con motilidad vagal) y lo absorbido pasa a la sangre
        e = self.estomago
        frac = 1.0 - math.exp(-h * _acota(org['motilidad_gastrica'], 0.2, 3.0) / 1.5)
        sale = {k: e[k] * frac for k in ('nutrientes', 'agua', 'sal', 'toxinas', 'patogenos')}
        for k, v in sale.items():
            e[k] -= v
        e['volumen'] *= 1.0 - frac
        self.toxinas = min(1.0, self.toxinas + sale['toxinas'])
        self.infeccion = min(1.0, self.infeccion + 0.5 * sale['patogenos'])

        # ---- energía: la glucosa se gasta, se repone de las reservas y lo que sobra se almacena
        G = self.glucosa + sale['nutrientes'] / self.C_GLUC
        G -= M * h / self.C_GLUC * 1.2 * G / (G + 0.2)
        flujo = 6.0 * (G - 1.0) * h
        if flujo > 0.0:
            flujo = min(flujo, (self.R_MAX - self.reservas) / self.C_GLUC)
        else:
            flujo *= (self.reservas / (self.reservas + 5.0)
                      * (1.0 + 0.3 * max(0.0, self.adrenalina - 1.0) + 0.2 * max(0.0, self.cortisol - 1.0)))
        G -= flujo
        self.reservas = _acota(self.reservas + flujo * self.C_GLUC, 0.0, self.R_MAX)
        self.glucosa = _acota(G, 0.05, 3.0)

        # ---- agua, sal y sangre
        orina = 0.0015 * _acota(2.0 - self.vasopresina, 0.2, 2.0) + 0.3 * max(0.0, self.agua - 1.02)
        self.agua += sale['agua'] - h * (0.0010 + orina + 0.02 * self.sudor + 0.0005 * self.ventilacion)
        self.agua = _acota(self.agua, 0.6, 1.15)
        self.sal = self.sal + sale['sal'] - h * self.sal / 6.0
        self.vejiga = min(1.0, self.vejiga + h * orina * 40.0)
        if org['sacro'] > 2.0 and self.vejiga > 0.3:
            self.vejiga = 0.0
            self.sucesos.append('miccion')
        self.sangre = _acota(self.sangre - h * self.sangrado + h * (1.0 - self.sangre) / 48.0, 0.3, 1.0)
        self.sangrado = _hacia(self.sangrado, 0.0, h, 0.5)

        # ---- temperatura central (°C por hora del cuerpo; el metabolismo basal calienta 1,17 °C/h y, con aire
        # quieto y tono vascular basal, se equilibra con 22 °C de aire: es un cuerpo con ropa ligera)
        vaso = _acota(1.6 - 0.6 * self.vasoconstriccion, 0.4, 1.6)
        produce = 1.17 * (basal + 0.8 * 12.0 * trabajo + 1.5 * termo)
        abrigo = 1.0 - self.ropa * sum(AREA_PIEL[p] for p in CUBIERTAS)      # el abrigo tapa tres cuartos de la piel
        pierde = 0.078 * (T - self.ambiente) * vaso * self.viento * abrigo + 6.0 * self.sudor
        self.temperatura = _acota(T + h * (produce - pierde), 20.0, 45.0)

        # ---- infección, defensas, fiebre y toxinas
        I, N = self.infeccion, self.inmunidad
        defensa = (1.0 - 0.3 * _acota(self.cortisol - 1.0, 0.0, 1.0)) * (0.6 + 0.4 * min(1.0, self.glucosa / 0.9))
        self.infeccion = _acota(I + h * (0.35 * I * (1.0 - I) - 0.9 * N * I), 0.0, 1.0)
        if self.infeccion < 1e-3:
            self.infeccion = 0.0
        self.inmunidad = _acota(N + h * (0.30 * I * (1.0 - N) * defensa - N / 200.0), 0.02, 1.0)
        self.pirogenos = _hacia(self.pirogenos, min(1.0, 2.0 * self.infeccion), h, 0.5)
        self.toxinas = _acota(self.toxinas + h * (0.15 * self.infeccion - self.toxinas / 3.0), 0.0, 1.0)
        self.malestar = _acota(max(1.2 * self.infeccion, self.toxinas)
                                      + 0.5 * _acota(self.temperatura - 38.5, 0.0, 3.0) / 3.0, 0.0, 1.0)
        self.nausea = _acota(2.0 * e['toxinas'] + e['patogenos'] + 0.6 * self.toxinas
                                    + 2.0 * max(0.0, e['volumen'] - 0.9), 0.0, 1.0)

        # ---- hambre y saciedad
        vacio = _acota(1.0 - e['volumen'] / 0.3, 0.0, 1.0)
        ayuno = _acota((1.05 - self.glucosa) / 0.15, 0.0, 1.0)       # con la glucosa alta de una comida no hay hambre
        hambre = (vacio * ayuno * (0.35 + 0.65 * (1.0 - self.reservas / self.R_MAX))
                  + 1.5 * _acota(0.9 - self.glucosa, 0.0, 1.0))
        self.grelina = _hacia(self.grelina, min(1.0, hambre) * (1.0 - 0.7 * self.malestar), h, 0.5)
        self.leptina = _acota(self.reservas / self.R_MAX + 0.4 * _acota(self.glucosa - 1.0, 0.0, 1.0)
                                     + 0.3 * self.malestar, 0.0, 1.0)

        # ---- curación de las heridas
        for k in self.dano:
            self.dano[k] = _hacia(self.dano[k], 0.0, h, 48.0)

        # ---- integridad: fuera de los márgenes compatibles con la vida, la salud cae
        riesgo = (max(0.0, 0.45 - self.glucosa) * 4.0 + max(0.0, 0.90 - self.agua) * 10.0
                  + max(0.0, self.temperatura - 41.0) + max(0.0, 32.0 - self.temperatura) * 0.5
                  + max(0.0, 0.75 - self.o2) * 4.0 + max(0.0, self.toxinas - 0.8) * 5.0 + max(0.0, 0.6 - self.sangre) * 5.0)
        self.salud = _acota(self.salud + dt * (1.0 / 300.0 if riesgo == 0.0 else -riesgo / 30.0), 0.0, 1.0)
        if self.vivo and self.salud <= 0.0:
            self.sucesos.append('muerte')
        self.vivo = self.salud > 0.0

    # ------------------------------------------------------------------ lo que el cuerpo le dice al cerebro
    def volemia(self):
        return _acota((1.0 + 1.5 * (self.agua - 1.0)) * self.sangre, 0.3, 1.3)

    def osmolaridad(self):
        return (1.0 + self.sal) / self.agua

    def senales(self):
        """Desviación normalizada (-1 ... +1) de cada variable que tiene sensor en la red."""
        vol = self.volemia()
        return dict(
            barorreceptores=(self.presion - 1.0) / 0.35,
            quimiorreceptores_O2=(0.95 - self.o2) / 0.25 if self.o2 < 0.95 else 0.0,
            distension_gastrica=(self.estomago['volumen'] - 0.2) / 0.6,
            nausea_visceral=self.nausea,
            grelina_hambre=(self.grelina - 0.3) / 0.6,
            leptina_saciedad=(self.leptina - 0.6) / 0.35,
            glucosa=(self.glucosa - 0.95) / 0.5,
            osmolaridad=(self.osmolaridad() - 1.0) / 0.06,
            angiotensina_volemia=max(0.0, (1.0 - vol) / 0.2) + 0.5 * max(0.0, (0.9 - self.presion) / 0.3),
            # la fiebre: los pirógenos desplazan el punto de ajuste de las neuronas sensibles al calor
            temperatura_central=(self.temperatura - (37.0 + 2.5 * self.pirogenos)) / 1.5,
            toxinas_sangre=self.toxinas,
            CO2_pH=(self.co2 - 1.0) / 0.3)

    def temperatura_piel(self):
        """°C de la piel de cada región: entre la del ambiente y la central.  Es el equilibrio entre el
        calor que trae la sangre (más con vasodilatación) y el que se lleva el aire (más con viento,
        humedad o sin abrigo; menos bajo una manta): con aire quieto (viento 1) y tono vascular basal
        la piel está al 70 % del camino del ambiente a la temperatura central.  El abrigo de más (`ropa`
        del ambiente) tapa el tronco, las piernas y los pies; la cara, los brazos y las manos van al aire."""
        k0 = _acota(0.95 - 0.25 * self.vasoconstriccion, 0.3, 0.95)
        r = k0 / (1.0 - k0)
        t = {}
        for p in REGIONES_CUERPO + ['cara']:
            v = self.viento * (1.0 - self.ropa if p in CUBIERTAS else 1.0)
            k = r / (r + max(0.05, v))
            tp = self.ambiente + (self.temperatura - self.ambiente) * k
            for lado in LADOS:
                t[f'{p}_{lado}'] = tp
        return t

    def dolor_sordo(self):
        """Dolor sostenido de cada región: tejido dañado, el ardor del músculo agotado, el de las
        piernas y la espalda cansadas de estar de pie y el de una presión sostenida sobre lo duro."""
        d = dict(self.dano)
        fp = self.fatiga_postural
        postural = {p: 0.5 * max(0.0, (fp[k] - 0.35) / 0.65)
                    for p, k in (('pie', 'piernas'), ('pierna', 'piernas'), ('tronco', 'espalda'))}
        for lado in LADOS:
            f = self.fatiga[lado].reshape(10, 2).mean(1)
            for p in REGIONES_CUERPO:
                fm = float(np.mean([f[s] for s, r in enumerate(REGION_DE_SEGMENTO) if r == p]))
                d[f'{p}_{lado}'] += 0.6 * max(0.0, 2.0 * (fm - 0.5)) + postural.get(p, 0.0)
        for k, x in self.apoyo.items():
            d[k] += 0.4 * max(0.0, x - 0.3) / 0.7
        return d

    def sensibilizacion(self):
        """Hiperalgesia: la enfermedad y las heridas bajan el umbral del dolor."""
        return _acota(0.6 * self.malestar + 0.5 * max(self.dano.values()), 0.0, 1.0)

    def capacidad(self):
        """Fuerza disponible de cada músculo (1 = íntegra): la reducen la fatiga, la falta de
        glucosa u oxígeno, la enfermedad y las heridas de su región."""
        general = ((1.0 - 0.4 * self.malestar) * _acota(self.glucosa / 0.7, 0.3, 1.0)
                   * _acota((self.o2 - 0.5) / 0.4, 0.2, 1.0))
        out = {}
        fp = self.fatiga_postural
        postural = np.repeat([1.0 - 0.3 * (fp['piernas'] if r in ('pie', 'pierna') else fp['espalda'] if r == 'tronco' else 0.0)
                              for r in REGION_DE_SEGMENTO], 2)
        for lado in LADOS:
            herida = np.repeat([self.dano[f'{r}_{lado}'] for r in REGION_DE_SEGMENTO], 2)
            out[lado] = general * (1.0 - 0.6 * self.fatiga[lado]) * (1.0 - 0.5 * herida) * postural
        return out

    def cansancio(self):
        """Índice global (0-1) para mostrar: fatiga muscular y postural, falta de energía y enfermedad."""
        fm = float(np.mean([self.fatiga[lado].mean() for lado in LADOS]))
        fp = max(self.fatiga_postural.values())
        return _acota(fm + 0.5 * fp + 1.5 * max(0.0, 0.85 - self.glucosa) + 0.5 * self.malestar, 0.0, 1.0)

    def adenosina_extra(self):
        """Aporte de adenosina al encéfalo (en niveles tónicos): la enfermedad da sueño.
        Es la única señal del cuerpo que no entra por una neurona receptora (hipótesis del modelo)."""
        return 0.8 * self.malestar

    def estado(self):
        r = lambda x: round(float(x), 3)          # noqa: E731
        return dict(
            horas=r(self.t_cuerpo), vivo=self.vivo, salud=r(self.salud),
            energia=dict(glucosa=r(self.glucosa), reservas=r(self.reservas / self.R_MAX), hambre=r(self.grelina),
                         saciedad=r(self.leptina), estomago=r(self.estomago['volumen']), metabolismo=r(self.metabolismo)),
            agua=dict(agua=r(self.agua), osmolaridad=r(self.osmolaridad()), volemia=r(self.volemia()), vejiga=r(self.vejiga)),
            temperatura=dict(central=r(self.temperatura), ambiente=r(self.ambiente), sudor=r(self.sudor),
                             fiebre=r(2.5 * self.pirogenos)),
            respiracion=dict(ventilacion=r(self.ventilacion), co2=r(self.co2), oxigeno=r(self.o2)),
            circulacion=dict(frecuencia=r(self.fc), presion=r(self.presion), adrenalina=r(self.adrenalina)),
            cansancio=dict(indice=r(self.cansancio()), fatiga_muscular=r(np.mean([f.mean() for f in self.fatiga.values()])),
                           fatiga_maxima=r(max(f.max() for f in self.fatiga.values())),
                           piernas=r(self.fatiga_postural['piernas']), espalda=r(self.fatiga_postural['espalda'])),
            postura=dict(tipo=self.postura, respaldo=self.respaldo,
                         apoyo={k: r(v) for k, v in self.apoyo.items() if v > 0.005}),
            enfermedad=dict(infeccion=r(self.infeccion), defensas=r(self.inmunidad), toxinas=r(self.toxinas),
                            malestar=r(self.malestar), nausea=r(self.nausea)),
            dolor=dict(heridas={k: r(v) for k, v in self.dano.items() if v > 0.005},
                       sensibilizacion=r(self.sensibilizacion())),
            hormonas=dict(cortisol=r(self.cortisol), tiroides=r(self.tiroides), vasopresina=r(self.vasopresina),
                          melatonina=r(self.melatonina)),
            pupila=dict(I=r(self.pupila['I']), D=r(self.pupila['D'])), sucesos=list(self.sucesos))
