# -*- coding: utf-8 -*-
"""
Capa 1 (entrada): los ÓRGANOS DE LOS SENTIDOS.

Cada clase es un transductor: recibe una magnitud FÍSICA del mundo (luminancia,
presión sonora, concentración de un olor, lo que hay sobre la lengua, presión y
temperatura sobre la piel, ángulos de las articulaciones, giro de la cabeza,
estado del medio interno) y fija la tasa de disparo de las neuronas receptoras
que en la red representan ese órgano.  No decide nada ni interpreta nada: lo
que significa cada señal lo aprende (o lo trae cableado) el cerebro.

Convenio común de tasas.  Cada población receptora tiene una tasa espontánea
(`base`) y una tasa con estímulo intenso (`activa` = min(80, max(4·base, 25)),
la misma con la que la red se desarrolló).  Los transductores calculan una
respuesta normalizada r en [-1, 1] y

        r >= 0   ->  base + (activa - base) · r
        r <  0   ->  base · (1 + r)                 (por debajo de la espontánea)

Qué es de la base de conocimiento y qué es parámetro del modelo: la ORGANIZACIÓN
(hemirretinas y quiasma, células ON y OFF, tonotopía, una línea marcada por
sabor, somatotopía, pares de canales semicirculares en contrafase, sensores
humorales) sale de `brain-map/`; las CURVAS (umbrales, márgenes dinámicos,
constantes de adaptación, campo visual, aumento foveal) son valores elegidos y
se pueden cambiar al construir cada órgano.
"""
import math
import zlib

import numpy as np

from ..genoma.entradas import CARA, CUERPO, GLOMERULOS, HUMORAL, SABORES, VISCERAS

LADOS = ('I', 'D')
ALIAS_CARA = {'V1': 'V1_oftalmica', 'V2': 'V2_maxilar', 'V3': 'V3_mandibular',
              'frente': 'V1_oftalmica', 'mejilla': 'V2_maxilar', 'menton': 'V3_mandibular'}
G_TIERRA = 9.81


def tasa(haz, r):
    """Respuesta normalizada r en [-1, 1] -> tasa de disparo (Hz) de un haz receptor."""
    r = np.clip(r, -1.0, 1.0)
    return np.where(r >= 0.0, haz.base + (haz.activa - haz.base) * r, haz.base * (1.0 + r))


class Adaptacion:
    """Receptor que se adapta: responde al valor sostenido con una fracción `tonica`
    y al cambio respecto de su pasado reciente (constante `tau_ms`) con el resto.
    `apagado` > 0 añade respuesta al cese del estímulo (receptores de adaptación rápida)."""

    def __init__(self, n, tau_ms, tonica, apagado=0.0):
        self.media = np.zeros(n, np.float64)
        self.tau, self.tonica, self.apagado = float(tau_ms), float(tonica), float(apagado)

    def __call__(self, s, dt_ms):
        s = np.asarray(s, np.float64)
        cambio = s - self.media
        self.media += (1.0 - math.exp(-dt_ms / self.tau)) * cambio
        r = self.tonica * s + (1.0 - self.tonica) * np.maximum(cambio, 0.0)
        if self.apagado:
            r = r + self.apagado * np.maximum(-cambio, 0.0)
        return r


# =============================================================================== VISTA
def luminancia(imagen):
    """Imagen (lista o matriz; gris o RGB; 0-1 o 0-255) -> luminancia float32 en [0, 1].
    La red no tiene canales cromáticos (solo células ON y OFF): el color se pierde."""
    a = np.asarray(imagen)
    entero = a.dtype.kind in 'ui'
    a = a.astype(np.float32)
    if a.ndim == 3:
        a = a[..., :3] @ np.array([0.299, 0.587, 0.114], np.float32)
    if entero or a.max(initial=0.0) > 1.5:
        a = a / 255.0
    return np.clip(a, 0.0, 1.0)


def _potencia(t, g):
    return np.sign(t) * np.abs(t) ** g


class Vista:
    """Retina de los dos ojos.

    Entrada física: una imagen de luminancia por ojo.  Cada célula ganglionar tiene
    un campo receptor centro-periferia en una dirección visual fija respecto de la
    fóvea; las ON responden a incrementos de luz en su centro y las OFF a decrementos,
    en el espacio (contraste con la periferia) y en el tiempo (cambio respecto del
    instante anterior).  Las células con melanopsina (ipRGC) miden la luz total.

    Reparto: la mitad del campo visual del lado del ojo (campo temporal) cae en la
    hemirretina NASAL, la otra mitad en la TEMPORAL.  En las cuatro láminas x = 0 es
    el meridiano vertical (fóvea), x = 1 la periferia, y = 0 abajo e y = 1 arriba: así
    los puntos correspondientes de los dos ojos caen en el mismo sitio del geniculado.

    alfa_max, eps_max  semicampo horizontal y vertical que cubre la retina (grados)
    fovea              exponente del aumento foveal (1 = muestreo uniforme)
    """
    L0 = 0.02            # suelo de oscuridad del contraste

    def __init__(self, nervios, alfa_max=60.0, eps_max=45.0, fovea=1.5, k_espacial=2.0, k_temporal=2.0,
                 tau_adaptacion_ms=600.0, tau_temporal_ms=80.0):
        self.N = nervios
        self.alfa_max, self.eps_max, self.fovea = float(alfa_max), float(eps_max), float(fovea)
        self.k_esp, self.k_temp = float(k_espacial), float(k_temporal)
        self.tau_ad, self.tau_t = float(tau_adaptacion_ms), float(tau_temporal_ms)
        # patrón de muestreo de un campo receptor (en radios del centro): centro estrecho y periferia ancha
        ang8 = np.arange(8) * math.pi / 4
        ang12 = np.arange(12) * math.pi / 6 + math.pi / 12
        pc = np.concatenate([[[0.0, 0.0]], 0.6 * np.c_[np.cos(ang8), np.sin(ang8)]])
        ps = np.concatenate([[[0.0, 0.0]], 1.5 * np.c_[np.cos(ang8), np.sin(ang8)],
                             2.7 * np.c_[np.cos(ang12), np.sin(ang12)]])
        wc = np.exp(-(pc ** 2).sum(1) / (2 * 0.5 ** 2))
        ws = np.exp(-(ps ** 2).sum(1) / (2 * 1.5 ** 2))
        self._wc, self._ws = wc / wc.sum(), ws / ws.sum()
        self.ojos = {}
        for lado in LADOS:
            haces, az0, el0, rho, on = [], [], [], [], []
            for mitad in ('nasal', 'temporal'):
                h = nervios.ent[f'ent.retina.{lado}.{mitad}']
                # hemicampo que ve: la hemirretina nasal ve el campo temporal (el del lado del ojo)
                signo = (-1.0 if lado == 'I' else 1.0) * (1.0 if mitad == 'nasal' else -1.0)
                t = 2.0 * h.y - 1.0
                az0.append(signo * self.alfa_max * _potencia(h.x, self.fovea))
                el0.append(self.eps_max * _potencia(t, self.fovea))
                daz = self.alfa_max * (_potencia(h.x + 0.5 / h.ancho, self.fovea)
                                       - _potencia(h.x - 0.5 / h.ancho, self.fovea))
                dele = self.eps_max * (_potencia(t + 1.0 / h.alto, self.fovea)
                                       - _potencia(t - 1.0 / h.alto, self.fovea))
                rho.append(0.5 * np.sqrt(daz * dele))
                on.append(h.g == h.orden.index('ON'))
                haces.append(h)
            az0, el0, rho, on = (np.concatenate(v) for v in (az0, el0, rho, on))
            self.ojos[lado] = dict(
                haces=haces, on=on, az=az0, el=el0, rho=rho,
                az_c=az0[:, None] + rho[:, None] * pc[None, :, 0], el_c=el0[:, None] + rho[:, None] * pc[None, :, 1],
                az_s=az0[:, None] + rho[:, None] * ps[None, :, 0], el_s=el0[:, None] + rho[:, None] * ps[None, :, 1],
                ip=nervios.ent[f'ent.retina.{lado}.iprgc'], Lad=None, Lp=None, Lps=None, luz=0.0, r=np.zeros(len(az0)),
                entero=np.concatenate([np.full(h.n, h.entero) for h in haces]))

    # ------------------------------------------------------------------
    @staticmethod
    def _pixel(az, el, campo, proyeccion, forma):
        """Dirección visual (grados; azimut + a la derecha, elevación + arriba) -> índice de píxel."""
        alto, ancho = forma
        if proyeccion == 'angular':
            u = 0.5 + az / campo[0]
            v = 0.5 - el / campo[1]
            ok = np.ones(az.shape, bool)
        else:                                            # cámara de perspectiva
            ok = np.abs(az) < 89.0
            ra = np.radians(np.where(ok, az, 0.0))
            u = 0.5 + 0.5 * np.tan(ra) / math.tan(math.radians(campo[0] / 2.0))
            v = 0.5 - 0.5 * np.tan(np.radians(np.clip(el, -89.0, 89.0))) / (
                np.cos(ra) * math.tan(math.radians(campo[1] / 2.0)))
        ok &= (u >= 0.0) & (u < 1.0) & (v >= 0.0) & (v < 1.0)
        col = np.clip((u * ancho).astype(np.int64), 0, ancho - 1)
        fil = np.clip((v * alto).astype(np.int64), 0, alto - 1)
        return fil * ancho + col, ok

    def ver(self, lado, imagen, dt_ms, campo=(120.0, 90.0), proyeccion='perspectiva', azimut=0.0, elevacion=0.0,
            parpado=1.0, pupila=4.0, mirada='recorte'):
        """Proyecta una imagen sobre la retina de un ojo.

        imagen      luminancia (o RGB) del campo visual; None = reposo (campo gris uniforme)
        campo       ángulo (horizontal, vertical) que abarca la imagen, en grados
        proyeccion  'perspectiva' (cámara de un motor gráfico) o 'angular' (píxeles equiangulares)
        azimut, elevacion   giro del ojo respecto de la cabeza (grados): lo fijan los músculos oculares
        parpado     apertura del párpado (0 cerrado ... 1 abierto);  pupila: diámetro en mm
        mirada      'recorte': la imagen está fija a la cabeza y el ojo la recorre;
                    'mundo': el mundo ya giró la cámara con el ojo (la imagen está centrada en la fóvea)
        Devuelve la iluminación retiniana media (0-1)."""
        o = self.ojos[lado]
        if imagen is None:
            for h in o['haces']:
                self.N.reposo(h.nombre)
            self.N.reposo(o['ip'].nombre)
            o['Lp'] = o['Lps'] = None
            return None
        img = luminancia(imagen)
        plano = img.ravel()
        d_az, d_el = (azimut, elevacion) if mirada == 'recorte' else (0.0, 0.0)
        luz = float(np.clip(parpado, 0.0, 1.0)) * float(np.clip((pupila / 4.0) ** 2, 0.2, 4.0))
        ic, okc = self._pixel(o['az_c'] + d_az, o['el_c'] + d_el, campo, proyeccion, img.shape)
        isur, oks = self._pixel(o['az_s'] + d_az, o['el_s'] + d_el, campo, proyeccion, img.shape)
        # lo que queda fuera de la imagen no es negro: vale el gris al que está adaptado el ojo (la luminancia
        # media de lo que sí ve), para que el borde de la imagen no sea un contorno que atraiga la mirada
        fc, fs = okc @ self._wc, oks @ self._ws
        Sc, Ss = (plano[ic] * okc) @ self._wc, (plano[isur] * oks) @ self._ws
        dentro = fc > 0.5
        if dentro.any():
            media = float((Sc[dentro] / fc[dentro]).mean()) * luz
        else:
            media = o['Lad'] if o['Lad'] is not None else 0.0
        if o['Lad'] is None:
            o['Lad'] = media
        Lc = Sc * luz + (1.0 - fc) * o['Lad']
        Ls = Ss * luz + (1.0 - fs) * o['Lad']
        if o['Lp'] is None:                              # primera imagen: sin transitorio de encendido
            o['Lp'] = Lc.copy()
        o['Lad'] += (1.0 - math.exp(-dt_ms / self.tau_ad)) * (media - o['Lad'])
        norma = 0.5 * Ls + 0.5 * o['Lad'] + self.L0
        cambia = Lc - o['Lp']
        if o['entero'].min() < 1.0:                      # el alrededor también resta de los cambios: un parpadeo no enciende la retina entera
            if o['Lps'] is None:
                o['Lps'] = Ls.copy()
            cambia = cambia - (1.0 - o['entero']) * (Ls - o['Lps'])
            o['Lps'] = o['Lps'] + (1.0 - math.exp(-dt_ms / self.tau_t)) * (Ls - o['Lps'])
        d = self.k_esp * (Lc - Ls) / norma + self.k_temp * cambia / norma
        o['Lp'] += (1.0 - math.exp(-dt_ms / self.tau_t)) * (Lc - o['Lp'])
        r = np.where(o['on'], d, -d)
        r = np.where(r >= 0.0, r, 0.6 * r)               # el estímulo contrario solo frena en parte
        o['r'], o['luz'] = r, media
        a = 0
        for h in o['haces']:
            self.N.fijar(h.nombre, tasa(h, r[a:a + h.n]))
            a += h.n
        ip = o['ip']
        self.N.fijar(ip.nombre, ip.activa * math.log2(1.0 + min(1.0, media)))
        return media

    def descripcion(self):
        d = dict(semicampo_grados=[self.alfa_max, self.eps_max], aumento_foveal=self.fovea, ojos={})
        for lado, o in self.ojos.items():
            h = o['haces'][0]
            d['ojos'][lado] = dict(celdas_por_hemirretina=[h.ancho, h.alto], ganglionares=int(len(o['az'])),
                                   iprgc=o['ip'].n)
        return d


# =============================================================================== OÍDO
class Oido:
    """Cóclea de los dos oídos: 12 bandas de frecuencia (f01 graves ... f12 agudos).

    Entrada física: la onda de presión sonora en cada oído (pascales) o, si el mundo
    no sintetiza audio, el nivel en dB SPL de cada banda.  Dentro de una banda las
    fibras tienen umbrales escalonados (eje secundario de la lámina): la intensidad
    se codifica por la tasa y por el número de fibras reclutadas.

    Límite del modelo: las tasas se fijan cada 10 ms, así que no hay fase ni
    diferencias de tiempo entre oídos; la dirección de un sonido solo llega como
    diferencia de NIVEL entre los dos oídos."""
    F_MIN, F_MAX = 125.0, 8000.0

    def __init__(self, nervios, umbral_db=10.0, escalon_db=40.0, margen_db=40.0, ventana_ms=40.0):
        self.N = nervios
        self.haz = {lado: nervios.ent[f'ent.coclea.{lado}.ganglio_espiral'] for lado in LADOS}
        nb = len(self.haz['I'].orden)
        paso = math.log2(self.F_MAX / self.F_MIN) / (nb - 1)
        self.centros = self.F_MIN * 2.0 ** (paso * np.arange(nb))
        self.bordes = self.F_MIN * 2.0 ** (paso * (np.arange(nb + 1) - 0.5))
        self.margen, self.ventana_ms = float(margen_db), float(ventana_ms)
        self.umbral = {lado: umbral_db + escalon_db * h.y for lado, h in self.haz.items()}
        self.adapta = {lado: Adaptacion(h.n, 50.0, 0.6) for lado, h in self.haz.items()}
        self._onda = {lado: np.zeros(0, np.float32) for lado in LADOS}
        self.nivel = {lado: np.full(nb, -20.0) for lado in LADOS}

    def espectro(self, lado, onda, fs):
        """Onda de presión (Pa) de este tic -> nivel (dB SPL) de cada banda, con una ventana deslizante."""
        n = max(64, int(fs * self.ventana_ms / 1000.0))
        b = np.concatenate([self._onda[lado], np.asarray(onda, np.float32).ravel()])[-n:]
        self._onda[lado] = b
        if len(b) < n:
            b = np.concatenate([np.zeros(n - len(b), np.float32), b])
        w = np.hanning(n)
        P = np.abs(np.fft.rfft(b * w)) ** 2
        f = np.fft.rfftfreq(n, 1.0 / fs)
        ms = np.array([P[(f >= a) & (f < c)].sum() for a, c in zip(self.bordes[:-1], self.bordes[1:])])
        ms = 2.0 * ms / (n * n * float((w ** 2).mean()))                  # valor cuadrático medio por banda (Pa²)
        return 10.0 * np.log10(np.maximum(ms, 1e-20) / (2e-5) ** 2)

    def oir(self, lado, dt_ms, onda=None, fs=16000, bandas_db=None):
        h = self.haz[lado]
        if onda is not None:
            L = self.espectro(lado, onda, fs)
        elif bandas_db is not None:
            L = np.asarray(bandas_db, np.float64)
        else:
            L = np.full(len(self.centros), -20.0)
        self.nivel[lado] = L
        s = np.clip((L[h.g] - self.umbral[lado]) / self.margen, 0.0, 1.0)
        self.N.fijar(h.nombre, tasa(h, self.adapta[lado](s, dt_ms)))

    def desde_fuentes(self, fuentes):
        """Fuentes puntuales -> nivel por banda en cada oído.

        Cada fuente: {'hz': tono | 'bandas_db': [12 niveles a 1 m], 'db': nivel a 1 m,
                      'azimut': grados (+ a la derecha), 'distancia': m}.
        Atenuación con la distancia de 6 dB al doblarla y sombra de la cabeza creciente
        con la frecuencia (hasta 15 dB en los agudos): valores elegidos."""
        nb = len(self.centros)
        pot = {lado: np.full(nb, 1e-3) for lado in LADOS}
        sombra = 15.0 * np.clip(np.log2(self.centros / 500.0) / 3.0, 0.0, 1.0)
        for f in fuentes:
            if 'bandas_db' in f:
                L = np.asarray(f['bandas_db'], np.float64)
            else:
                L = np.full(nb, -40.0)
                L[int(np.argmin(np.abs(np.log(self.centros / float(f.get('hz', 1000.0))))))] = float(f.get('db', 60.0))
            L = L - 20.0 * math.log10(max(0.1, float(f.get('distancia', 1.0))))
            s = math.sin(math.radians(float(f.get('azimut', 0.0))))
            pot['I'] += 10.0 ** ((L - sombra * max(0.0, s)) / 10.0)
            pot['D'] += 10.0 ** ((L - sombra * max(0.0, -s)) / 10.0)
        return {lado: 10.0 * np.log10(p) for lado, p in pot.items()}

    def descripcion(self):
        return dict(bandas=len(self.centros), hz_centro=[round(float(f), 1) for f in self.centros],
                    fibras_por_banda=self.haz['I'].alto)


# =============================================================================== OLFATO
def firma_olor(nombre, clases=16):
    """Afinidad de un odorante por cada clase de receptor.  La base de conocimiento no
    da afinidades reales: la firma se deriva del nombre de forma determinista (cuatro
    clases con afinidad decreciente), de modo que cada olor tenga siempre el mismo código."""
    rng = np.random.default_rng(zlib.crc32(str(nombre).encode('utf-8')))
    v = np.zeros(clases)
    v[rng.choice(clases, 4, replace=False)] = (1.0, 0.7, 0.45, 0.25)
    return v


class Olfato:
    """Mucosa olfativa de las dos fosas nasales: 16 clases de receptor (g01 ... g16).

    Entrada física: la concentración (0-1) de cada odorante en el aire de cada fosa.
    Cada odorante activa varias clases con distinta afinidad (código combinatorio) y
    la respuesta satura con la concentración.  El olor solo llega con flujo de aire."""

    def __init__(self, nervios, tabla=None, K=0.25):
        self.N = nervios
        self.haz = {lado: nervios.ent[f'ent.olfato.{lado}.orn'] for lado in LADOS}
        self.tabla = {k: np.asarray(v, np.float64) for k, v in (tabla or {}).items()}
        self.K = {lado: K * 10.0 ** (h.y - 0.5) for lado, h in self.haz.items()}       # sensibilidades escalonadas
        self.adapta = {lado: Adaptacion(h.n, 3000.0, 0.35) for lado, h in self.haz.items()}

    def firma(self, nombre):
        if nombre not in self.tabla:
            self.tabla[nombre] = firma_olor(nombre, len(GLOMERULOS))
        return self.tabla[nombre]

    def oler(self, lado, dt_ms, olores=None, flujo=1.0):
        h = self.haz[lado]
        R = np.zeros(len(GLOMERULOS))
        if isinstance(olores, dict):
            for nombre, c in olores.items():
                R += self.firma(nombre) * max(0.0, float(c))
        elif olores is not None:
            R += np.asarray(olores, np.float64)
        R = R[h.g] * float(np.clip(flujo, 0.0, 1.0))
        self.N.fijar(h.nombre, tasa(h, self.adapta[lado](R / (R + self.K[lado]), dt_ms)))


# =============================================================================== GUSTO
class Gusto:
    """Lengua: una línea marcada por cualidad (dulce, salado, ácido, amargo, umami).

    Entrada física: la concentración (0-1) de cada cualidad en lo que toca la lengua.
    La valencia NO la pone la interfaz: en la red el dulce y el umami llegan al
    hipotálamo lateral y a la dopamina, y el amargo a la habénula lateral."""

    def __init__(self, nervios, tabla=None, K=0.25, n=1.5):
        self.N = nervios
        self.haz = {lado: nervios.ent[f'ent.gusto.{lado}.ganglios'] for lado in LADOS}
        self.tabla = dict(tabla or {})                   # sustancia -> {cualidad: concentración}
        self.n = n
        self.K = {lado: K * 10.0 ** (0.6 * (h.y - 0.5)) for lado, h in self.haz.items()}
        self.adapta = {lado: Adaptacion(h.n, 4000.0, 0.5) for lado, h in self.haz.items()}

    def perfil(self, sabores):
        """{'dulce': 0.8, 'manzana': 1.0, ...} -> vector de las cinco cualidades."""
        c = np.zeros(len(SABORES))
        for k, v in (sabores or {}).items():
            if k in SABORES:
                c[SABORES.index(k)] += float(v)
            elif k in self.tabla:
                for q, w in self.tabla[k].items():
                    c[SABORES.index(q)] += float(v) * float(w)
        return np.clip(c, 0.0, None)

    def saborear(self, lado, dt_ms, sabores=None):
        h = self.haz[lado]
        c = self.perfil(sabores)[h.g] ** self.n
        self.N.fijar(h.nombre, tasa(h, self.adapta[lado](c / (c + self.K[lado] ** self.n), dt_ms)))


# =============================================================================== PIEL
def parte_y_grupo(parte):
    """'mano' -> ('cuerpo', 'mano');  'V2' o 'mejilla' -> ('cara', 'V2_maxilar')."""
    parte = ALIAS_CARA.get(parte, parte)
    if parte in CUERPO:
        return 'cuerpo', parte
    if parte in CARA:
        return 'cara', parte
    raise KeyError(f'parte del cuerpo desconocida: {parte} (válidas: {CUERPO + CARA})')


class Piel:
    """Piel de todo el cuerpo: tacto, tacto afectivo, dolor y temperatura.

    Regiones: pie, pierna, tronco, brazo y mano de cada lado, y las tres ramas del
    trigémino de cada lado de la cara (V1 frente y ojo, V2 mejilla y labio superior,
    V3 mandíbula y labio inferior).  Cada región es una lámina (u, v) en [0,1]²:
    u sigue el orden del homúnculo (del pie hacia la mano), v rodea el miembro
    (0,5 = cara dorsal: espalda, nalgas, dorso del brazo; 0 y 1 = cara ventral).

    tacto        presión de cada contacto: 0-1 inocua; el exceso sobre `umbral_dolor` duele
    temperatura  de la piel de cada región en °C (neutra a 33 °C).  Un contacto con
                 `efusividad` (W·s^½/m²·K) y `temperatura` (la del objeto) fija la de la piel
                 bajo él con la fórmula de contacto de dos sólidos semiinfinitos
                     T = (e_piel·T_piel + e·T_objeto) / (e_piel + e),   e_piel ≈ 1100,
                 y solo en su mancha (u, v, radio): por eso la piedra (≈ 2000) y el hierro
                 (≈ 14000) se notan fríos y la lana (≈ 60) o la madera (≈ 400) no, aunque
                 estén a la misma temperatura.  Sin `efusividad`, `temperatura` es la de la
                 piel bajo el contacto (convenio anterior).
    tacto afectivo  aferentes C táctiles de la piel con vello (pierna, tronco, brazo y cara;
                 no las hay en la mano ni en el pie): un contacto con `deslizamiento` (cm/s)
                 las activa con una U invertida que culmina hacia 3 cm/s (Löken 2009: 1-10
                 cm/s), mejor cuanto más suave y más cerca de la temperatura de la piel
                 (Ackerley 2014).  Un contacto quieto apenas las mueve.  Se fatigan con la
                 caricia repetida (adaptación de unos segundos).
    dolor        mecánico (presión excesiva), térmico (> 45 °C o < 10 °C) y el que
                 mantiene el tejido dañado; la sensibilización baja los umbrales.
    La analgesia endógena no está aquí: la pone la red (compuerta opioide de las
    vías `ent.dolor.*`).  Las curvas (U invertida, ajuste a la temperatura) son
    parámetros elegidos a partir de esos trabajos."""
    T_NEUTRA = 33.0
    E_PIEL = 1100.0
    CT_PARTES = ('pierna', 'tronco', 'brazo', 'cara')
    CT_OPTIMA = 3.0          # cm/s

    def __init__(self, nervios, umbral_dolor=1.0):
        self.N = nervios
        self.umbral_dolor = float(umbral_dolor)
        self.tacto, self.dolor, self.calor, self.frio, self.ct = {}, {}, {}, {}, {}
        self.adapta, self.adapta_ct = {}, {}
        for lado in LADOS:
            for zona in ('cuerpo', 'cara'):
                t = nervios.ent[f'ent.tacto.{lado}.{zona}']
                self.tacto[lado, zona] = t
                self.dolor[lado, zona] = nervios.ent[f'ent.dolor.{lado}.{zona}']
                self.adapta[lado, zona] = Adaptacion(t.n, 60.0, 0.35, apagado=0.3)
            self.calor[lado] = nervios.ent[f'ent.calor.{lado}.piel']
            self.frio[lado] = nervios.ent[f'ent.frio.{lado}.piel']
            h = nervios.ent.get(f'ent.tacto_afectivo.{lado}.piel')      # los genomas anteriores no las tienen
            if h is not None:
                self.ct[lado] = h
                self.adapta_ct[lado] = Adaptacion(h.n, 3000.0, 0.6)
        self.regiones = [f'{p}_{lado}' for lado in LADOS for p in CUERPO + CARA]
        self.ultimo_ct = 0.0

    @classmethod
    def temperatura_contacto(cls, t_piel, t_objeto, efusividad):
        """°C de la superficie de contacto entre la piel y un objeto (dos sólidos semiinfinitos)."""
        e = max(0.0, float(efusividad))
        return (cls.E_PIEL * t_piel + e * t_objeto) / (cls.E_PIEL + e)

    @classmethod
    def caricia(cls, deslizamiento, presion, t_contacto):
        """Respuesta (0-1) de las fibras C táctiles a un contacto: U invertida en la velocidad,
        mejor con presión suave y a la temperatura de la piel."""
        v = max(0.0, float(deslizamiento))
        if v < 0.05:
            f_v = 0.12                                        # contacto quieto: casi nada
        else:
            f_v = 0.12 + 0.88 * math.exp(-math.log(v / cls.CT_OPTIMA) ** 2 / (2.0 * 0.8 ** 2))
        p = max(0.0, float(presion))
        f_p = min(1.0, p / 0.15) * (1.0 if p <= 0.7 else max(0.3, 1.0 - 1.2 * (p - 0.7)))
        f_t = math.exp(-((float(t_contacto) - 32.0) / 6.0) ** 2)
        return f_v * f_p * f_t

    @staticmethod
    def _mancha(h, grupo, c):
        """Perfil espacial (0-1) de un contacto sobre las neuronas de una región."""
        a, b = h.local(grupo)
        radio = c.get('radio')
        if radio is None or radio >= 1.0:
            return a, b, np.ones(b - a)
        d2 = (h.x[a:b] - float(c.get('u', 0.5))) ** 2 + (h.y[a:b] - float(c.get('v', 0.5))) ** 2
        return a, b, np.exp(-d2 / (2.0 * max(1e-3, float(radio)) ** 2))

    def sentir(self, dt_ms, contactos=(), temperatura=None, dolor=(), dano=None, sensibilizacion=0.0):
        """contactos   [{'parte', 'lado', 'u', 'v', 'radio', 'presion', 'temperatura', 'efusividad',
                      'deslizamiento', 'vibracion'}]
        temperatura {región: °C} de la piel (lo que falte, neutra)
        dolor       [{'parte', 'lado', 'intensidad', 'u', 'v', 'radio'}] estímulos nocivos directos
        dano        {región: 0-1} tejido dañado: dolor sordo y sostenido en toda la región
        sensibilizacion  0-1: hiperalgesia (baja el umbral del dolor mecánico y térmico)"""
        P = {k: np.zeros(h.n) for k, h in self.tacto.items()}
        D = {k: np.zeros(h.n) for k, h in self.dolor.items()}
        C = {lado: np.zeros(h.n) for lado, h in self.ct.items()}
        temp = dict(temperatura or {})
        termicos = []                                    # (lado, grupo térmico, contacto, °C bajo él)
        umbral = self.umbral_dolor * (1.0 - 0.5 * float(np.clip(sensibilizacion, 0.0, 1.0)))
        for c in contactos:
            zona, grupo = parte_y_grupo(c['parte'])
            gt = 'cara' if zona == 'cara' else grupo
            for lado in (LADOS if c.get('lado') in (None, 'ambos') else (c['lado'],)):
                p = float(c.get('presion', 0.5))
                a, b, m = self._mancha(self.tacto[lado, zona], grupo, c)
                P[lado, zona][a:b] += m * (p + float(c.get('vibracion', 0.0)))
                if p > umbral:
                    a, b, m = self._mancha(self.dolor[lado, zona], grupo, c)
                    D[lado, zona][a:b] += m * (p - umbral)
                t_piel = float(temp.get(f'{gt}_{lado}', self.T_NEUTRA))
                t_c = t_piel
                if c.get('temperatura') is not None:
                    t_c = float(c['temperatura'])
                    if c.get('efusividad') is not None:
                        t_c = self.temperatura_contacto(t_piel, t_c, c['efusividad'])
                    termicos.append((lado, gt, c, t_c))
                if lado in self.ct and gt in self.CT_PARTES and c.get('deslizamiento') is not None:
                    a, b, m = self._mancha(self.ct[lado], gt, c)
                    C[lado][a:b] += m * self.caricia(c['deslizamiento'], p, t_c)
        for c in dolor:
            zona, grupo = parte_y_grupo(c['parte'])
            for lado in (LADOS if c.get('lado') in (None, 'ambos') else (c['lado'],)):
                a, b, m = self._mancha(self.dolor[lado, zona], grupo, c)
                D[lado, zona][a:b] += m * float(c.get('intensidad', 1.0))
        for region, d in (dano or {}).items():
            parte, lado = region.rsplit('_', 1)
            zona, grupo = parte_y_grupo(parte)
            a, b = self.dolor[lado, zona].local(grupo)
            D[lado, zona][a:b] += float(d) * (1.0 + float(sensibilizacion))
        # temperatura: la de cada región (parte del cuerpo o toda la cara) y, encima, la de cada
        # contacto en su mancha
        for lado in LADOS:
            hc, hf = self.calor[lado], self.frio[lado]
            Tc, Tf = np.empty(hc.n), np.empty(hf.n)
            for g in hc.orden:
                T = float(temp.get(f'{g}_{lado}', self.T_NEUTRA))
                a, b = hc.local(g)
                Tc[a:b] = T
                a, b = hf.local(g)
                Tf[a:b] = T
            for l2, g, c, t_c in termicos:
                if l2 != lado:
                    continue
                a, b, m = self._mancha(hc, g, c)
                Tc[a:b] += m * (t_c - Tc[a:b])
                a, b, m = self._mancha(hf, g, c)
                Tf[a:b] += m * (t_c - Tf[a:b])
            for g in hc.orden:                           # quemadura o congelación: duele el punto más extremo
                a, b = hc.local(g)
                T_alta, T_baja = float(Tc[a:b].max()), float(Tc[a:b].min())
                quema = max(0.0, (T_alta - (45.0 - 5.0 * sensibilizacion)) / 8.0) + max(0.0, (10.0 - T_baja) / 10.0)
                if quema > 0.0:
                    for zona, grupos in (('cara', CARA),) if g == 'cara' else (('cuerpo', [g]),):
                        for gg in grupos:
                            a, b = self.dolor[lado, zona].local(gg)
                            D[lado, zona][a:b] += quema
            self.N.fijar(hc.nombre, tasa(hc, (Tc - self.T_NEUTRA) / 10.0))
            self.N.fijar(hf.nombre, tasa(hf, (self.T_NEUTRA - Tf) / 15.0))
        ct = 0.0
        for lado, h in self.ct.items():
            r = self.adapta_ct[lado](np.clip(C[lado], 0.0, 1.2), dt_ms)
            self.N.fijar(h.nombre, tasa(h, r))
            ct += float(np.clip(r, 0.0, 1.0).mean())
        self.ultimo_ct = ct / max(1, len(self.ct))
        total = 0.0
        for k, h in self.tacto.items():
            s = np.log1p(9.0 * np.clip(P[k], 0.0, 1.5)) / math.log(10.0)        # compresión logarítmica
            self.N.fijar(h.nombre, tasa(h, self.adapta[k](s, dt_ms)))
        for k, h in self.dolor.items():
            self.N.fijar(h.nombre, tasa(h, D[k]))
            total += float(np.clip(D[k], 0.0, 1.0).mean())
        return total / len(self.dolor)                   # dolor medio que entra por los nociceptores (0-1)

    def descripcion(self):
        t = self.tacto['I', 'cuerpo']
        c = self.tacto['I', 'cara']
        d = dict(regiones=self.regiones, tactiles_por_region_del_cuerpo=[t.ancho, t.alto],
                 tactiles_por_rama_de_la_cara=[c.ancho, c.alto],
                 nociceptores_por_region=[self.dolor['I', 'cuerpo'].ancho, self.dolor['I', 'cuerpo'].alto])
        if self.ct:
            h = self.ct['I']
            d['tacto_afectivo'] = dict(partes=list(self.CT_PARTES), fibras_C_por_lado=h.n,
                                       velocidad_optima_cm_s=self.CT_OPTIMA)
        return d


# =============================================================================== PROPIOCEPCIÓN
class Propiocepcion:
    """Husos musculares y órganos tendinosos de los 40 músculos del cuerpo y de la mandíbula.

    Entrada física: el ángulo normalizado q de cada articulación (-1 extensión
    completa ... +1 flexión completa), su velocidad (1/s) y la fuerza de cada
    músculo (0-1).  El huso de un músculo dispara más cuanto más estirado está y
    cuanto más deprisa se estira: el del flexor crece al extender y el del extensor
    al flexionar.  Cada aferente ocupa en su lámina la posición de su músculo, de
    modo que el reflejo miotático cableado (aferente -> motoneuronas de la misma
    posición) le devuelve la señal al segmento que se estiró.

    En las redes pequeñas la lámina tiene menos columnas que músculos: entonces cada
    columna es un segmento, sus filas alternan huso del flexor y huso del extensor, y
    con menos de cuatro filas no hay órganos tendinosos (no se siente la fuerza)."""
    K_VEL = 0.3          # s: peso de la velocidad de estiramiento
    TENDON = 0.75        # las filas con y >= TENDON son órganos tendinosos (fuerza), si hay al menos cuatro filas
    GAMMA = 0.4          # fuerza del músculo (0-1) con la que sus husos sienten del todo, en los genomas con reflejo de estiramiento propio

    def __init__(self, nervios, segmentos):
        self.N = nervios
        self.segmentos = list(segmentos)
        ns = len(self.segmentos)
        nm = 2 * ns
        self.haz, self.musculo, self.antagonista, self.tendon = {}, {}, {}, {}
        for lado in LADOS:
            h = nervios.ent[f'ent.propio.{lado}.cuerpo']
            self.haz[lado] = h
            columnas = int(round(h.n / h.alto))
            if columnas >= nm:                               # hay columnas para cada músculo
                m = np.minimum((h.px * nm).astype(np.int64), nm - 1)
                self.musculo[lado] = self.antagonista[lado] = m
            else:                                            # una columna por segmento: las filas alternan
                seg = np.minimum((h.px * ns).astype(np.int64), ns - 1)
                turno = (np.minimum((h.y * h.alto).astype(np.int64), h.alto - 1) if h.alto > 1
                         else np.minimum((h.px * columnas).astype(np.int64), columnas - 1)) % 2
                self.musculo[lado] = 2 * seg + turno         # 0 = flexor, 1 = extensor
                self.antagonista[lado] = 2 * seg + 1 - turno
            self.tendon[lado] = (h.y >= self.TENDON) if h.alto >= 4 else np.zeros(h.n, bool)
        self.mand = {lado: nervios.ent[f'ent.propio.{lado}.mandibula'] for lado in LADOS}
        # órganos tendinosos por músculo (fibras Ib), si el genoma los tiene: la fuerza que soporta cada uno
        self.ib = {lado: nervios.ent.get(f'ent.tendon.{lado}.cuerpo') for lado in LADOS}
        # fibras Ia del reflejo de estiramiento, si el genoma las tiene: los husos, una columna por músculo y sin mezclar con los tendones
        self.ia = {lado: nervios.ent.get(f'ent.huso.{lado}.cuerpo') for lado in LADOS}
        # lo mismo en la boca y el cuello: la carga de los músculos que la abren y la cierran y de los que giran la cabeza
        self.ibc = {lado: nervios.ent.get(f'ent.tendon.{lado}.cabeza') for lado in LADOS}

    def sentir(self, angulos, velocidades, fuerzas, mandibula=0.15, v_mandibula=0.0, propias=None, cabeza=None):
        """angulos, velocidades: {lado: vector por segmento};  fuerzas: {lado: vector por músculo}
        (flexor y extensor de cada segmento, en el orden de las motoneuronas);  cabeza: carga -1..+1 de los músculos que
        abren la boca ('mandibula') y giran la cabeza a la derecha ('giro') cuando otro las lleva (negativa: la de sus contrarios)."""
        cabeza = cabeza or {}
        for lado in LADOS:
            h = self.haz[lado]
            q = np.asarray(angulos[lado], np.float64)
            w = np.asarray(velocidades[lado], np.float64)
            huso = np.empty(2 * len(q))
            huso[0::2] = -q + self.K_VEL * np.maximum(-w, 0.0)          # flexores: se estiran al extender
            huso[1::2] = q + self.K_VEL * np.maximum(w, 0.0)            # extensores: se estiran al flexionar
            if self.ia[lado] is not None:
                ia, s = self.ia[lado], huso
                if ia.gamma < 1.0 and propias is not None:
                    # la orden que tensa un músculo tensa también sus husos (motoneuronas beta, y gamma a la vez que las alfa):
                    # con el músculo flojo sienten poco, y el reflejo crece con la tensión (valor elegido: entero desde GAMMA)
                    s = huso * (ia.gamma + (1.0 - ia.gamma) * np.minimum(np.asarray(propias[lado], np.float64) / self.GAMMA, 1.0))
                self.N.fijar(ia.nombre, tasa(ia, s[ia.g]))
            f = np.asarray(fuerzas[lado], np.float64) / 0.6             # fuerza reclutada: 0 con el músculo relajado
            m = self.musculo[lado]
            carga = 0.5 * (f[m] + f[self.antagonista[lado]])            # el tendón de una columna compartida
            self.N.fijar(h.nombre, tasa(h, np.where(self.tendon[lado], carga, huso[m])))
            if self.ib[lado] is not None:
                # la descarga Ib que provoca la contracción del propio músculo se filtra antes de llegar a sus
                # dianas (inhibición presináptica: Zytnicki y cols. 1990; Lafleur y cols. 1992): pasa la fuerza
                # que el músculo soporta por encima de la que él mismo recluta, que es la carga ajena
                fi = f
                k = getattr(self.ib[lado], 'presinaptica', 0.0)
                if k and propias is not None:
                    fi = np.maximum(f - k * np.asarray(propias[lado], np.float64) / 0.6, 0.0)
                self.N.fijar(self.ib[lado].nombre, tasa(self.ib[lado], fi[self.ib[lado].g]))
            if self.ibc[lado] is not None:
                b = cabeza.get('mandibula', 0.0)
                g = cabeza.get('giro', 0.0) * (1.0 if lado == 'I' else -1.0)     # a la derecha la gira el esternocleidomastoideo izquierdo
                r = np.maximum((b, -b, g, -g), 0.0) / 0.6                        # abre, cierra, el de este lado, el del otro (genoma/aprendizaje.CABEZA)
                self.N.fijar(self.ibc[lado].nombre, tasa(self.ibc[lado], r[self.ibc[lado].g]))
            hm = self.mand[lado]
            self.N.fijar(hm.nombre, tasa(hm, (mandibula - 0.15) / 0.85 + self.K_VEL * max(0.0, v_mandibula)))


# =============================================================================== VESTÍBULO
class Vestibulo:
    """Laberinto de los dos oídos: tres canales semicirculares y dos órganos otolíticos.

    Entrada física (en el sistema de la cabeza):
      giro         velocidad angular [guiñada (+ hacia la izquierda), cabeceo (+ nariz arriba),
                   balanceo (+ oreja derecha abajo)] en rad/s
      aceleracion  fuerza específica [adelante, izquierda, arriba] en m/s², gravedad incluida
                   (erguido y quieto: (0, 0, 9.81))
    Los canales de un lado y del otro trabajan en contrafase alrededor de su tasa de
    reposo.  El utrículo codifica la fuerza horizontal (inclinación o aceleración,
    indistinguibles, como en el órgano real) con células de dirección preferente
    repartida; el sáculo, la vertical respecto de 1 g."""
    W_MAX = 3.5          # rad/s que saturan un canal (unos 200 grados/s)

    def __init__(self, nervios):
        self.N = nervios
        self.haz = {lado: nervios.ent[f'ent.vestibular.{lado}.ganglio'] for lado in LADOS}

    def sentir(self, giro=(0.0, 0.0, 0.0), aceleracion=(0.0, 0.0, G_TIERRA)):
        gui, cab, bal = (float(v) for v in giro)
        ax, ay, az = (float(v) for v in aceleracion)
        for lado in LADOS:
            h = self.haz[lado]
            s = 1.0 if lado == 'I' else -1.0
            r = np.zeros(h.n)
            a, b = h.local('canal_horizontal')
            r[a:b] = s * gui / self.W_MAX
            a, b = h.local('canal_anterior')
            r[a:b] = (-cab - s * bal) / (math.sqrt(2.0) * self.W_MAX)
            a, b = h.local('canal_posterior')
            r[a:b] = (cab - s * bal) / (math.sqrt(2.0) * self.W_MAX)
            a, b = h.local('utriculo')
            fi = 2.0 * math.pi * (h.y[a:b] + 0.125 * s)
            r[a:b] = (ax * np.cos(fi) + ay * np.sin(fi)) / G_TIERRA
            a, b = h.local('saculo')
            r[a:b] = np.where(h.y[a:b] < 0.5, 1.0, -1.0) * (az - G_TIERRA) / G_TIERRA
            self.N.fijar(h.nombre, tasa(h, r))


# =============================================================================== INTEROCEPCIÓN
class Interocepcion:
    """Sensores del medio interno: aferentes del vago y sensores humorales del hipotálamo y el bulbo.

    Entrada: la desviación normalizada r en [-1, 1] de cada variable respecto de su valor
    normal (la calcula `fisiologia.MedioInterno` o la da el mundo):
      viscerales  barorreceptores, quimiorreceptores_O2, distension_gastrica, nausea_visceral
      humorales   grelina_hambre, leptina_saciedad, glucosa, osmolaridad, angiotensina_volemia,
                  temperatura_central, toxinas_sangre, CO2_pH"""

    def __init__(self, nervios):
        self.N = nervios
        self.vago = {lado: nervios.ent[f'ent.visceral.{lado}.vago'] for lado in LADOS}
        self.humoral = nervios.ent['ent.humoral.M.sensores']

    def sentir(self, senales):
        for h in list(self.vago.values()) + [self.humoral]:
            r = np.zeros(h.n)
            for g in h.orden:
                a, b = h.local(g)
                r[a:b] = float(senales.get(g, 0.0))
            self.N.fijar(h.nombre, tasa(h, r))

    @staticmethod
    def canales():
        return list(VISCERAS) + list(HUMORAL)
