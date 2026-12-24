# -*- coding: utf-8 -*-
"""
Las lecciones, de la más fácil a la más difícil.  `leccion.py` cuenta cómo es una.

Sentado, con alguien que le ofrece una cosa:   cabeza, mirar, tronco, tocar, agarrar, boca, seguir, elegir, recordar
Sentado ante una mesa:                         mover, comer
De pie, con un andador:                        de_pie, pasos, andar, ir, buscar
Acostado:                                      dormir
"""
import math

import numpy as np

from .leccion import CABEZA, CORREA, PIERNAS, SENTADO, Leccion, brazo
from .maestro import MANO_ABIERTA, MANO_CERRADA, Brazo, Marcha, en_los_dos, mirar_a, rad, suave

IMAN = {f'iman_{e}': 1.0 for e in ('x', 'y', 'z', 'giro_x', 'giro_y', 'giro_z')}
ABAJO = np.array([0.0, 0.0, -1.0])
APARTE, DEBAJO = np.array([0.35, 0.0, -0.15]), np.array([0.0, 0.0, -0.15])        # por dónde se acerca una cosa a una mano
# un trozo de pan (cerebro/interfaz/medio.py entiende estos campos)
PAN = dict(sabores=dict(dulce=0.5, salado=0.2, umami=0.2), olor=dict(comida=0.6), nutrientes=0.25, volumen=0.03,
           temperatura=33.0)
PODRIDO = dict(sabores=dict(amargo=0.8, acido=0.3), olor=dict(podrido=0.6), nutrientes=0.0, volumen=0.01, temperatura=20.0)


def huele(m, de, a='boca', fuerza=0.6, lejos=1.2):
    """El olor de una cosa: más fuerte cuanto más cerca de la nariz."""
    d = float(np.linalg.norm(m.lugar[de] - m.lugar[a]))
    return round(fuerza * max(0.0, 1.0 - d / lejos), 3)


# ====================================================================== sentado, con alguien que le ofrece una cosa
class Ofrecida(Leccion):
    """Alguien le ofrece una cosa.  `ofrecer` la lleva a un sitio; `soltar` la deja caer."""
    escena = 'sentado'
    arranque = IMAN                                    # la tiene quien la ofrece, desde el principio

    def preparar(self):
        self.origen = self.c.partes[self.c.indice['presentador']].lugar
        self.brazo = Brazo(self.c, 'D')

    def ofrecer(self, punto, giro=0.0):
        d = np.asarray(punto, float) - self.origen
        self.motores.update(IMAN, ofrece_x=float(d[0]), ofrece_y=float(d[1]), ofrece_z=float(d[2]), ofrece_giro=float(giro))

    def soltar(self):
        self.motores.update({k: 0.0 for k in IMAN})

    def llevar_cosa(self, hasta, segundos, giro=0.0, fase=None):
        """La cosa va de donde se ofrece ahora a otro sitio, sin saltos."""
        if fase:
            self.empezar(fase)
        desde = self.origen + [self.motores.get(f'ofrece_{e}', 0.0) for e in 'xyz']
        giro0 = self.motores.get('ofrece_giro', 0.0)
        n = max(1, round(segundos / self.m.dt))
        for k in range(1, n + 1):
            u = k / n
            self.ofrecer(desde + u * (np.asarray(hasta, float) - desde), giro0 + u * (giro - giro0))
            yield

    def enderezar(self):
        """Si se dobló lo que nadie le sujeta, alguien lo pone derecho antes de seguir: también en el examen."""
        if not self.erguido(self.m):
            tomadas, self.tomadas = self.tomadas, {n: 1.0 for n in self.sueltas}
            yield from self.quieto(1.0, 'lo enderezan')
            self.tomadas = tomadas

    def giro_de_la_mano(self, q):
        """Cuánto hay que girar la cosa para que cruce la palma, desde como empezó."""
        eje = self.c.lugar('agarre_D', q)[1][:, 1]
        a = math.atan2(-eje[0], eje[1]) - math.radians(40)
        return (a + math.pi / 2) % math.pi - math.pi / 2         # un palito es igual del derecho y del revés

    def espera(self):
        """Un rato al azar antes de cada vez: que no se pueda acertar contando el tiempo."""
        yield from self.quieto(float(self.rng.uniform(0.2, 2.2)), 'espera')

    def mano_delante(self):
        """La postura con la mano delante del cuerpo y los dedos hacia abajo, dónde queda la mano, y el giro que cruza su palma."""
        postura, _ = self.brazo.a([0.32, 0.0, 0.92], {**self.m.q, 'tronco': 0.0, 'tronco_lado': 0.0}, ABAJO)
        return postura, self.c.lugar('agarre_D', postura)[0], self.giro_de_la_mano(postura)

    def poner_en(self, mano, giro):
        """Le ponen la cosa en la mano, entre los dedos: desde abajo."""
        yield from self.llevar_cosa(mano + DEBAJO, 0.4, giro, 'llega')
        yield from self.llevar_cosa(mano, 0.7, giro)


class Cabeza(Ofrecida):
    """La silla se inclina despacio adelante y atrás, y la cabeza tiene que quedar derecha."""
    nombre, titulo = 'cabeza', 'Sostener la cabeza'
    aprende, sujeta = CABEZA, CORREA                   # también que no se le caiga de lado, que el examen lo cuenta
    segundos, aprobado, depende = 40.0, 0.8, True
    vaiven = 12.0                                      # cuántos grados se inclina la silla
    crece = dict(vaiven=(4.0, 24.0, 4.0))

    def guion(self):
        self.ofrecer([0.9, 0.0, 1.3])
        t0 = float(self.rng.uniform(0, 8))
        while True:
            a = math.radians(self.vaiven) * math.sin(2 * math.pi * (self.m.t + t0) / 8.0) * min(1.0, self.m.t / 2.0)
            self.postura.update(tronco=a, cuello=-a)
            self.fase = 'adelante' if a > 0 else 'atras'
            yield

    def medir(self, m):
        if m.t > 2.0:                                  # lo que tarda en caerse una cabeza que nadie sostiene
            self.va_bien(m.medidas['cabeza']['logrado'] > 0)
            self.apuntar('derecha', m.medidas['cabeza']['logrado'])
            self.apuntar('adelante_grados', m.medidas['cabeza']['adelante'])

    def nota(self):
        return self.media('derecha')


class Mirar(Ofrecida):
    """Una cosa aparece cada vez en otro lado, y hay que volver la cara hacia ella."""
    nombre, titulo = 'mirar', 'Mirar lo que aparece'
    aprende, sujeta = CABEZA, CORREA
    segundos, aprobado, depende = 60.0, 0.7, True
    centro, ancho, alto, cada, tarda = 20.0, 55.0, 20.0, 4.0, 1.5       # nunca aparece de frente: ahí bastaría con no mover la cabeza
    crece = dict(ancho=(5.0, 70.0, 30.0), cada=(-0.5, 2.5, 6.0), sin_correa=[False, True])

    def guion(self):
        while True:
            yield from self.enderezar()
            a = math.radians(float(self.rng.uniform(self.centro, self.ancho)) * (1 if self.rng.random() < 0.5 else -1))
            b = math.radians(float(self.rng.uniform(-self.alto, self.alto * 0.5)))
            ojos = self.c.lugar('cabeza', {})[0] + [0.0, 0.0, 0.14]
            punto = ojos + 0.65 * np.array([math.cos(b) * math.cos(a), -math.cos(b) * math.sin(a), math.sin(b)])
            self.ofrecer(punto)
            self.empezar('derecha' if a > 0 else 'izquierda')
            yield from self.quieto(0.2)                # lo que se tarda en verla
            yield from self.ir(mirar_a(self.c, self.m.q, punto), 0.8)
            yield from self.quieto(self.cada - 1.0)

    def medir(self, m):
        if self.fase != 'lo enderezan' and self.en_fase > self.tarda:
            self.va_bien(m.medidas['mirar']['logrado'] > 0, 1.5)
            self.apuntar('mirando', m.medidas['mirar']['logrado'])
            self.apuntar('desvio_grados', m.medidas['mirar']['angulo'])

    def nota(self):
        return self.media('mirando')


class Tocar(Ofrecida):
    """Le ofrecen una cosa a su alcance, cada vez en otro sitio, y hay que tocarla con la mano derecha."""
    nombre, titulo = 'tocar', 'Alcanzar lo que le ofrecen'
    aprende, sujeta = brazo('D')[:3], CORREA + CABEZA
    segundos, aprobado, depende = 60.0, 0.7, True
    cerca, lejana, abajo, arriba = 0.28, 0.48, 0.80, 1.20
    radio = 0.06                                       # del centro de la palma a la cosa: ya la rozan los dedos
    crece = dict(radio=(-0.005, 0.03, 0.10), sin_correa=[False, True], sin_cuello=[False, True])
    reposo = {**SENTADO, 'dedos_mano_D': MANO_ABIERTA}

    def al_alcance(self):
        """Un sitio que la mano puede tocar, y la postura con la que se llega."""
        while True:
            x, z = float(self.rng.uniform(self.cerca, self.lejana)), float(self.rng.uniform(self.abajo, self.arriba))
            postura, falta = self.brazo.a([x, 0.0, z], {**self.m.q, 'tronco': 0.0, 'tronco_lado': 0.0})
            if falta < 0.01:
                return self.c.lugar('agarre_D', postura)[0], postura

    def guion(self):
        yield from self.quieto(0.5, 'reposo')
        while True:
            yield from self.enderezar()
            punto, postura = self.al_alcance()
            self.toco = False
            self.ofrecer(punto, self.giro_de_la_mano(postura))
            yield from self.quieto(0.3, 'ver')
            yield from self.ir(postura, 0.9, 'ir')
            yield from self.quieto(1.8, 'tocar')
            self.apuntar('tocadas', self.toco)
            self.ofrecer(punto + [0.35, 0.0, 0.1])
            yield from self.ir({n: self.reposo[n] for n in self.aprende}, 0.8, 'volver')
            yield from self.quieto(0.7, 'reposo')

    def medir(self, m):
        if self.fase in ('ir', 'tocar') and not self.toco and m.medidas['mano-d']['distancia'] < self.radio:
            self.toco = True
            self.acertar()
        if self.fase == 'tocar':
            self.apuntar('distancia', m.medidas['mano-d']['distancia'])

    def nota(self):
        return self.media('tocadas')


class Agarrar(Ofrecida):
    """Le ponen un palito en la mano, lo sueltan, y hay que sostenerlo."""
    nombre, titulo = 'agarrar', 'Agarrar y no soltar'
    aprende, sujeta = ('dedos_mano_D',), CORREA + CABEZA + brazo('D')[:3]
    segundos, aprobado, depende = 60.0, 0.7, True
    sostiene = 3.0
    le_abren = False                                   # como a un bebé: alguien le abre la mano, le pone la cosa y se la cierra
    callada = False                                    # ahora mismo, lo que le mueve otro (`tomadas`) no lo nota como una corrección
    firme = 0.8                                        # lo que aprieta, sumando la palma, los dedos y el pulgar, una mano que no lo va a soltar (suele apretar 1)
    crece = dict(sostiene=(3.0, None, 1.0), le_abren=[True, False], sin_correa=[False, True], sin_cuello=[False, True])
    reposo = {**SENTADO, 'dedos_mano_D': MANO_ABIERTA}

    def preparar(self):
        super().preparar()
        self.segundos = max(60.0, 8.0 * (self.sostiene + 4.5))

    def guion(self):
        postura, mano, giro = self.mano_delante()
        self.postura.update(postura)
        self.ofrecer(mano + APARTE, giro)
        yield from self.quieto(1.0, 'reposo')
        while True:
            self.le_mueven_los_dedos(False)
            yield from self.enderezar()
            yield from self.espera()
            if self.le_abren:
                self.le_mueven_los_dedos()
                yield from self.quieto(0.4, 'le abren la mano')
            yield from self.poner_en(mano, giro)
            yield from self.ir({'dedos_mano_D': MANO_CERRADA}, 0.4, 'cerrar')
            yield from self.quieto(0.4)
            self.soltar()
            self.le_mueven_los_dedos(False)
            yield from self.quieto(self.sostiene, 'sostener')
            self.apuntar('sostenidas', self.m.medidas['sostener']['logrado'])
            self.ofrecer(mano, giro)
            self.le_mueven_los_dedos()
            yield from self.quieto(0.4, 'devolver')
            yield from self.ir({'dedos_mano_D': MANO_ABIERTA}, 0.4, 'abrir')
            yield from self.llevar_cosa(mano + DEBAJO, 0.6, giro, 'se va')

    def le_mueven_los_dedos(self, si=True):
        """Alguien le abre la mano para darle la cosa o para quitársela.  No es un error suyo: si lo notara como los tirones del maestro,
        aprendería a abrir la mano justo cuando tiene algo dentro."""
        self.tomadas, self.callada = {'dedos_mano_D': 1.0} if si else {}, si

    def lejos(self, m):
        """Mientras lo sostiene, el maestro le aprieta la mano en cuanto afloja.  Si esperase a que se le cayera, le enseñaría a cerrar una
        mano vacía.  Y si se la abren y se la cierran, en lo demás no se le pide nada."""
        if self.fase == 'sostener':
            aprieta = sum(x['presion'] for x in m.obs['tacto'] if x['parte'] == 'mano' and x['lado'] == 'D')
            return 1.0 if m.medidas['sostener']['mano'] < 0.045 and aprieta < self.firme else 0.0
        return 0.0 if self.le_abren or self.callada else super().lejos(m)

    def medir(self, m):
        if self.fase == 'sostener' and self.en_fase > 0.5:
            self.va_bien(m.medidas['sostener']['logrado'] > 0)
            self.apuntar('tiempo_en_la_mano', m.medidas['sostener']['logrado'])

    def nota(self):
        return self.media('sostenidas')


class Boca(Ofrecida):
    """Le ponen pan en la mano: hay que llevarlo a la boca y abrirla."""
    nombre, titulo = 'boca', 'Llevarse el pan a la boca'
    aprende, sujeta = brazo('D')[:3] + ('mandibula',), CORREA + ('cuello_lado', 'dedos_mano_D') + CABEZA[:2]
    segundos, aprobado, depende = 60.0, 0.7, True
    camino = 1.0                                       # qué parte del camino hace él: el resto, alguien le lleva la mano
    crece = dict(camino=(0.2, 1.0, 0.2), sin_correa=[False, True], sin_cuello=[False, True])
    reposo = {**SENTADO, 'dedos_mano_D': MANO_ABIERTA}
    abierta = math.radians(22)
    olor, alimento = 'comida', PAN

    def que_le_dan(self):
        """Lo que le van a poner en la mano, y si es para la boca."""
        return 'comida', PAN, True

    def a_la_boca(self):
        """La postura que pone el pan en los labios, con la cara vuelta un poco hacia la mano."""
        q = {**self.m.q, 'tronco': 0.0, 'tronco_lado': 0.0, **rad(cuello=8, cuello_giro=12, cuello_lado=0)}
        boca, R = self.c.lugar('boca', q)
        postura, falta = self.brazo.a(boca + R @ [0.022, 0.0, -0.004], q, costado=True)
        return {**postura, **{n: q[n] for n in CABEZA}}, falta

    def guion(self):
        delante, mano, giro = self.mano_delante()
        boca, _ = self.a_la_boca()
        desde = {n: boca[n] + self.camino * (delante[n] - boca[n]) for n in delante}
        self.ofrecer(mano + APARTE, giro)
        while True:
            yield from self.enderezar()
            self.tomadas = {n: 1.0 for n in desde}             # hasta que empieza, le llevan el brazo: también en el examen
            yield from self.espera()
            self.olor, self.alimento, para_comer = self.que_le_dan()
            if self.m.medidas['sostener']['mano'] > 0.04:      # se le cayó, o todavía no lo tiene
                self.ofrecer(mano + APARTE, giro)
                yield from self.ir({**delante, 'dedos_mano_D': MANO_ABIERTA}, 0.8, 'le abren la mano')
                yield from self.poner_en(mano, giro)
                yield from self.ir({'dedos_mano_D': MANO_CERRADA}, 0.4, 'se lo dan')
                yield from self.quieto(0.3)
            self.soltar()
            self.comio = False
            yield from self.ir(desde, 0.8 if self.camino < 1.0 else 0.3)
            self.tomadas = {}
            yield from self.quieto(0.3, 'tiene')
            if para_comer:
                yield from self.ir(boca, 1.0, 'subir')
                yield from self.ir({'mandibula': self.abierta}, 0.3, 'comer')
                yield from self.quieto(1.2)
                self.apuntar('bocados', self.comio)
            else:
                yield from self.ir(delante, 1.0, 'dejarlo')
                yield from self.quieto(1.5)
                self.apuntar('rechazos', not self.comio)
            yield from self.ir({**delante, 'mandibula': 0.0}, 1.0, 'bajar')

    def medir(self, m):
        self.siente = {'olfato': {self.olor: huele(m, 'cosa')}}
        if self.fase in ('subir', 'comer', 'dejarlo'):
            cerca = m.medidas['boca']['logrado'] > 0
            if cerca and m.q['mandibula'] > math.radians(9) and not self.comio:
                self.comio = True
                if self.fase != 'dejarlo':
                    self.acertar()
            if cerca:
                self.siente['boca'] = {'alimento': self.alimento}
        if self.fase == 'comer':
            self.apuntar('distancia', m.medidas['boca']['distancia'])

    def nota(self):
        return self.media('bocados')


class Elegir(Boca):
    """Lo que le ponen en la mano unas veces huele a pan y otras a podrido.  Lo primero es para la boca, y lo segundo no.

    Cuenta la peor de las dos cosas: comérselo todo, o no comer nunca, es un cero."""
    nombre, titulo = 'elegir', 'Comer solo lo que huele bien'
    segundos = 90.0

    def que_le_dan(self):
        return ('comida', PAN, True) if self.rng.random() < 0.5 else ('podrido', PODRIDO, False)

    def nota(self):
        return min(self.media('bocados'), self.media('rechazos'))


class Seguir(Tocar):
    """Lo que le ofrecen no se queda quieto, y la mano tiene que ir con ello."""
    nombre, titulo = 'seguir', 'Seguir con la mano lo que se mueve'
    rapidez = 0.08                                     # metros por segundo
    crece = dict(rapidez=(0.04, 0.4, 0.04), radio=(-0.005, 0.04, 0.10), sin_correa=[False, True], sin_cuello=[False, True])

    def guion(self):
        yield from self.quieto(0.5, 'reposo')
        aqui, postura = self.al_alcance()
        self.ofrecer(aqui, self.giro_de_la_mano(postura))
        yield from self.ir(postura, 1.2, 'ir')
        while True:
            yield from self.enderezar()
            self.empezar('seguir')
            alla, _ = self.al_alcance()
            n = max(1, round(float(np.linalg.norm(alla - aqui)) / 0.04))
            for k in range(1, n + 1):                  # por sitios que la mano alcanza: no van en línea recta
                x, z = aqui[0] + k / n * (alla[0] - aqui[0]), aqui[2] + k / n * (alla[2] - aqui[2])
                postura, _ = self.brazo.a([x, 0.0, z], {**self.m.q, 'tronco': 0.0, 'tronco_lado': 0.0, **self.postura})
                sitio = self.c.lugar('agarre_D', postura)[0]
                desde = self.origen + [self.motores[f'ofrece_{e}'] for e in 'xyz']
                de, giro0, giro1 = {a: self.postura[a] for a in postura}, self.motores['ofrece_giro'], self.giro_de_la_mano(postura)
                pasos = max(1, round(float(np.linalg.norm(sitio - desde)) / self.rapidez / self.m.dt))
                for i in range(1, pasos + 1):
                    u = i / pasos
                    self.ofrecer(desde + u * (sitio - desde), giro0 + u * (giro1 - giro0))
                    self.postura.update({a: de[a] + u * (postura[a] - de[a]) for a in postura})
                    yield
            aqui = alla

    def medir(self, m):
        if self.fase == 'seguir':
            bien = m.medidas['mano-d']['distancia'] < self.radio
            self.va_bien(bien)
            self.apuntar('con_ella', bien)
            self.apuntar('distancia', m.medidas['mano-d']['distancia'])

    def nota(self):
        return self.media('con_ella')


class Recordar(Tocar):
    """Le enseñan una cosa y se la llevan.  Cuando suena un pitido, la mano tiene que ir a donde estaba."""
    nombre, titulo = 'recordar', 'Acordarse de dónde estaba'
    segundos, radio, demora = 90.0, 0.08, 1.0          # cuántos segundos pasan desde que se la llevan hasta el pitido
    crece = dict(demora=(1.0, None, 0.5), radio=(-0.01, 0.04, 0.12), sin_correa=[False, True])

    def guion(self):
        lejos = np.array([0.9, 0.0, 1.3])
        self.ofrecer(lejos)
        yield from self.quieto(0.5, 'reposo')
        while True:
            yield from self.enderezar()
            yield from self.espera()
            self.punto, postura = self.al_alcance()
            self.toco = False
            yield from self.llevar_cosa(self.punto, 0.5, self.giro_de_la_mano(postura), 'ver')
            yield from self.quieto(1.0)
            yield from self.llevar_cosa(lejos, 0.5, 0.0, 'se la llevan')
            yield from self.quieto(self.demora, 'recordar')
            self.siente = {'oido': {'fuentes': [dict(hz=1000.0, db=65.0, azimut=0.0, distancia=1.0)]}}
            yield from self.ir(postura, 0.9, 'ir')
            self.siente = {}
            yield from self.quieto(1.5, 'tocar')
            self.apuntar('tocadas', self.toco)
            yield from self.ir({n: self.reposo[n] for n in postura}, 0.8, 'volver')
            yield from self.quieto(0.7, 'reposo')

    def medir(self, m):
        if self.fase in ('ir', 'tocar'):
            falta = float(np.linalg.norm(m.lugar['agarre_D'] - self.punto))
            if falta < self.radio and not self.toco:
                self.toco = True
                self.acertar()
            if self.fase == 'tocar':
                self.apuntar('distancia', falta)


# ====================================================================== ante la mesa
class EnLaMesa(Leccion):
    """Un cubo en la mesa.  Quien lo mueve lo busca donde esté: si se le escapa, vuelve a por él."""
    aprende, sujeta = brazo('D'), CORREA + CABEZA
    segundos, intentos, aprobado, depende = 200.0, 10, 0.7, True
    desvio = 0.035                                     # a cuántos metros de su sitio puede estar el cubo, más cerca o más lejos
    crece = dict(desvio=(0.01, 0.035, 0.005), sin_correa=[False, True], sin_cuello=[False, True])
    reposo = {**SENTADO, 'dedos_mano_D': MANO_ABIERTA, **rad(cuello=30, hombro_D=4, codo_D=118, muneca_D=40)}
    encima = 0.11                                      # a qué altura se pasa por encima de las cosas

    def preparar(self):
        self.brazo = Brazo(self.c, 'D')

    def cambios(self):
        return dict(variacion=dict(objetos=dict(cubo=[self.desvio, 0.005, 0])))

    def sobre(self, punto, alto=0.0):
        """La postura con la mano sobre un punto y los dedos hacia abajo."""
        return self.brazo.a(np.asarray(punto) + [0.0, 0.0, alto], {**self.m.q, 'tronco': 0.0, 'tronco_lado': 0.0}, ABAJO)[0]

    def tiene(self):
        return self.m.medidas['sostener']['mano'] < 0.045

    def lejos(self, m):
        # con el cubo dentro, la mano no llega a cerrarse del todo
        lleno = self.postura['dedos_mano_D'] > m.q['dedos_mano_D'] and m.medidas['sostener']['mano'] < 0.045
        return max(abs(self.postura[n] - m.q[n]) / self.c.media(n) for n in self.aprende if not (lleno and n == 'dedos_mano_D'))

    def coger(self):
        """Va a por el cubo y lo levanta.  Lo intenta hasta que lo tiene en la mano."""
        while True:
            yield from self.ir({**self.sobre(self.m.lugar['cubo'], self.encima), 'dedos_mano_D': MANO_ABIERTA}, 0.8, 'acercar')
            yield from self.quieto(0.1)
            yield from self.ir(self.sobre(self.m.lugar['cubo'], 0.004), 0.5, 'bajar')
            yield from self.quieto(0.15)
            yield from self.ir({'dedos_mano_D': MANO_CERRADA}, 0.35, 'cerrar')
            yield from self.quieto(0.25)
            yield from self.ir(self.sobre(self.m.lugar['agarre_D'], self.encima), 0.6, 'levantar')
            if self.tiene():
                return


class Mover(EnLaMesa):
    """El cubo tiene que acabar en la bandeja, quieto y suelto."""
    nombre, titulo, escena = 'mover', 'Mover un cubo a la bandeja', 'mover'
    logro = 'tarea'

    def guion(self):
        while True:
            yield from self.coger()
            meta = self.m.lugar['destino']
            yield from self.ir(self.sobre(meta, self.encima), 0.7, 'llevar')
            if not self.tiene():
                continue
            yield from self.ir(self.sobre(meta, 0.008), 0.6, 'dejar')
            yield from self.ir({'dedos_mano_D': MANO_ABIERTA}, 0.3, 'soltar')
            yield from self.quieto(0.2)
            yield from self.ir(self.sobre(meta, self.encima + 0.03), 0.5, 'apartar')
            yield from self.ir({n: self.reposo[n] for n in self.aprende}, 0.6, 'volver')
            while self.m.medidas['tarea']['logrado'] > 0:
                yield

    def medir(self, m):
        self.apuntar('distancia', m.medidas['tarea']['distancia'])


class Comer(EnLaMesa):
    """El cubo es de pan: de la mesa a la boca."""
    nombre, titulo, escena = 'comer', 'Comer de la mesa', 'comer'
    logro = 'boca'
    aprende, sujeta = brazo('D') + ('mandibula',), CORREA + CABEZA
    abierta = math.radians(22)
    reposo = {**EnLaMesa.reposo, **rad(cuello=8, cuello_giro=12)}

    def guion(self):
        while True:
            yield from self.coger()
            q = {**self.m.q, 'tronco': 0.0, 'tronco_lado': 0.0, **{n: self.reposo[n] for n in CABEZA}}
            boca, R = self.c.lugar('boca', q)
            postura, _ = self.brazo.a(boca + R @ [0.03, 0.0, -0.004], q, costado=True,
                                      dentro=self.brazo.agarrado(self.m.q, self.m.lugar['cubo']))
            yield from self.ir(postura, 1.1, 'subir')
            yield from self.ir({'mandibula': self.abierta}, 0.3, 'comer')
            yield from self.quieto(1.0)
            yield from self.ir({**self.sobre([0.32, 0.0, 0.72]), 'mandibula': 0.0}, 1.0, 'volver')

    def medir(self, m):
        self.siente = {'olfato': {'comida': huele(m, 'cubo')}}
        if m.medidas['boca']['logrado'] > 0:
            self.siente['boca'] = {'alimento': PAN}
        self.apuntar('distancia', m.medidas['boca']['distancia'])


# ====================================================================== de pie, con un andador
def rumbo_de(giro):
    """Hacia dónde mira algo, en el suelo, dado su cuaternión."""
    w, x, y, z = giro
    r = np.array([1 - 2 * (y * y + z * z), 2 * (x * y + w * z)])
    return r / (np.linalg.norm(r) + 1e-9)


class ConAndador(Leccion):
    """De pie en un andador, que lleva una parte del peso y no deja volcar.  Si el alumno se cae, alguien lo levanta y lo devuelve a
    donde estaba: caerse hacia delante no sirve para avanzar.

    peso     la parte de su peso que lleva el andador, de 0 a 1
    derecho  cuánto le sostiene la cadera para que no se incline, de 0 a 1
    freno    cuánto lo sujeta alguien para que no ruede, de 0 a 1"""
    escena = 'de-pie'
    peso, derecho, freno = 0.5, 1.0, 0.0
    cae_s, levanta_s = 2.0, 2.0                        # lo que se espera antes de levantarlo, y lo que se tarda
    reposo = {**SENTADO, **en_los_dos(hombro=5, codo=15), **rad(cuello=0)}

    def preparar(self):
        self.marcha = Marcha(self.c)
        self.reposo = {**self.reposo, **self.marcha.quieto()}
        self.arranque = dict(arnes_alto=self.peso, arnes_adelante=1.0, arnes_lado=1.0, arnes_ladeo=self.derecho,
                             arnes_cabeceo=self.derecho, arnes_giro=1.0, ruedas=1.0)
        self.caido, self.solo = 0.0, 0.0
        self.sitio = None                              # dónde estaba el andador al empezar, o al dar el último paso
        self.faltaba = None                            # lo que le faltaba para volver ahí, hace un instante

    def paso(self, m):
        if m.empieza or self.sitio is None:
            self.sitio, self.faltaba = m.lugar['andador'][:2].copy(), None
        super().paso(m)

    def en_pie(self):
        return self.m.medidas['de-pie']['logrado'] > 0

    def lo_levantan(self):
        """¿Hay que levantarlo?  Si lleva un rato caído, sí."""
        self.caido = 0.0 if self.en_pie() else self.caido + self.m.dt
        return self.caido > self.cae_s

    def a_su_sitio(self, firme=10.0):
        """Lo que hay que empujar el andador para que vuelva a su sitio y se quede en él, de -1 a 1."""
        falta = float((self.sitio - self.m.lugar['andador'][:2]) @ rumbo_de(self.m.giro['andador']))
        rapidez = 0.0 if self.faltaba is None else (self.faltaba - falta) / self.m.dt
        self.faltaba = falta
        return max(-1.0, min(1.0, firme * falta - 3.0 * rapidez))

    def levantar(self):
        """El andador tira de él hacia arriba, le ponen las piernas y el tronco derechos, y lo llevan de vuelta a su sitio."""
        self.empezar('levantar')
        self.postura.update(self.marcha.quieto(), **rad(tronco=0, tronco_lado=0))
        self.motores['arnes_alto'] = 1.0
        self.tomadas = {n: 1.0 for n in PIERNAS + CORREA}
        self.faltaba = None
        for _ in range(round(self.levanta_s / self.m.dt)):
            self.motores['empuje'] = self.a_su_sitio(5.0)
            yield
        self.motores.update(empuje=0.0, arnes_alto=self.peso)
        yield from self.quieto(0.5)
        self.tomadas, self.caido, self.solo = {}, 0.0, 0.0

    def medir(self, m):
        self.solo = 0.0 if self.fase == 'levantar' or m.t < m.dt else self.solo + m.dt
        if self.solo > 1.0 or self.fase == 'levantar':  # un segundo es lo que tarda en caerse quien no se sostiene
            bien = self.fase != 'levantar' and self.en_pie()
            self.apuntar('de_pie', bien)
            if self.nombre == 'de_pie':
                self.va_bien(bien)
            self.apuntar('altura', m.medidas['de-pie']['altura'])


class DePie(ConAndador):
    """Aguantar de pie: las piernas empujan el suelo y el tronco no se dobla.

    El maestro pide las piernas rectas, que es como empieza un bebé.  Así ceder es siempre doblarse, y el error enseña siempre lo mismo: a
    empujar.  Pidiéndolas dobladas entre 27 y 51 grados, y subiendo y bajando, el error de cada músculo venía unas veces a un lado y otras al
    otro, y en cinco minutos los pesos no se movían (docs/ESTUDIO_APRENDIZAJE.md, apartado 27.9).  Doblarlas es lo siguiente.

    Lo primero es de pie con el andador sujeto (freno), como un bebé agarrado a un mueble.  Si rueda, además de empujar hay que guardar el
    equilibrio: el alumno que ya empujaba con las dos piernas rectas se iba con las ruedas, y aguantaba el 8 % del tiempo en vez de todo.

    baja    cuántos metros baja y sube la cadera"""
    nombre, titulo = 'de_pie', 'Sostenerse de pie'
    aprende, sujeta = PIERNAS + CORREA, CABEZA
    segundos, aprobado = 60.0, 0.8
    peso, baja, recta = 0.3, 0.0, 0.86
    crece = dict(peso=(-0.1, 0.0, 0.8), baja=(0.02, 0.08, 0.0), freno=(-0.25, 0.0, 1.0))

    def preparar(self):
        super().preparar()
        self.marcha.abajo = self.recta
        self.reposo = {**self.reposo, **self.marcha.quieto()}

    def guion(self):
        while True:
            abajo = self.marcha.abajo - self.baja * float(self.rng.uniform(0.0, 1.0))
            self.empezar('aguantar')
            desde, n = dict(self.postura), round(1.5 / self.m.dt)
            for k in range(1, n + 1 + round(1.0 / self.m.dt)):
                u = suave(k / n)
                self.postura.update({a: desde[a] + u * (v - desde[a]) for a, v in self.marcha.quieto(abajo).items()})
                self.motores['empuje'] = self.freno * self.a_su_sitio() if self.freno else 0.0
                yield
                if self.lo_levantan():
                    yield from self.levantar()
                    break

    def nota(self):
        return self.media('de_pie')


class Pasos(ConAndador):
    """Los primeros pasos: una pierna y otra, con el tronco sujeto y casi sin peso."""
    nombre, titulo = 'pasos', 'Dar pasos'
    aprende, sujeta = PIERNAS, CORREA + CABEZA
    segundos, aprobado = 60.0, 0.6
    peso, tarda, medio = 0.6, 1.2, 0.13
    zancada = 0.08                                     # cuánto tiene que adelantarse un pie al otro para que sea un paso
    crece = dict(peso=(-0.1, 0.0, 0.9))

    def preparar(self):
        super().preparar()
        self.marcha.tarda, self.marcha.medio = self.tarda, self.medio
        self.delante, self.pasos, self.metros, self.andando = 0, 0, 0.0, 0.0
        self.pisada = None                             # dónde estaba al dar el último paso

    def guion(self):
        self.delante, self.pisada = 0, None
        yield from self.quieto(0.6, 'de pie')
        while True:
            self.empezar('andar')
            while not self.lo_levantan():
                self.marcha.avanzar(self.m.dt)
                self.postura.update(self.marcha.postura(min(1.0, self.en_fase / 1.0)))
                yield
            yield from self.levantar()

    def medir(self, m):
        super().medir(m)
        if self.fase == 'levantar' or not self.en_pie():
            self.delante, self.pisada = 0, None        # caerse hacia delante no es andar
        if self.fase == 'levantar' or m.t < 1.0:
            return
        self.andando += m.dt
        rumbo = rumbo_de(m.giro['pelvis'])
        # un paso es adelantar un pie al otro, y luego el otro: temblar en el sitio, o deslizarse, no lo es
        d = float((m.lugar['pie_I'] - m.lugar['pie_D'])[:2] @ rumbo)
        if abs(d) > self.zancada and (d > 0) != (self.delante > 0) and self.en_pie():
            aqui = m.lugar['pelvis'][:2].copy()
            if self.delante:
                self.pasos += 1
                self.acertar()
                self.metros += float((aqui - self.pisada) @ rumbo)         # hacia atrás resta
            self.delante, self.pisada, self.sitio = 1 if d > 0 else -1, aqui, m.lugar['andador'][:2].copy()

    def pasos_por_minuto(self):
        return 60.0 * self.pasos / max(self.andando, 1e-9)

    def metros_por_minuto(self):
        return 60.0 * self.metros / max(self.andando, 1e-9)

    def resultado(self):
        return dict(super().resultado(), pasos_por_minuto=round(self.pasos_por_minuto(), 2),
                    metros_por_minuto=round(self.metros_por_minuto(), 3))

    def nota(self):
        """Los pasos que da, frente a los del maestro, mientras se tenga de pie."""
        return min(1.0, self.pasos_por_minuto() * self.tarda / 120.0) * self.media('de_pie')


class Andar(Pasos):
    """Caminar: avanzar, con más peso en las piernas y el tronco suelto."""
    nombre, titulo = 'andar', 'Caminar'
    aprende, sujeta = PIERNAS + CORREA, CABEZA
    peso = 0.3
    crece = dict(peso=(-0.1, 0.0, 0.8), derecho=(-0.25, 0.0, 1.0))

    def nota(self):
        """Lo que avanza, frente a lo que avanza el maestro, mientras se tenga de pie."""
        return min(1.0, max(0.0, self.metros_por_minuto() * self.tarda / (240.0 * self.medio))) * self.media('de_pie')


class Ir(Andar):
    """Caminar hasta una meta que cada vez está en otro lado.  El andador va hacia donde mira la cara."""
    nombre, titulo, escena, logro = 'ir', 'Ir hasta la meta', 'ir', 'meta'
    aprende, sujeta = PIERNAS + CORREA + ('cuello_giro',), ('cuello', 'cuello_lado')
    segundos, intentos, aprobado, depende = 400.0, 10, 0.7, True
    timon, a_los_lados = 0.6, 1.6                      # la meta, a 2 o 3 m por delante y hasta estos metros a un lado
    crece = dict(a_los_lados=(0.6, 4.0, 0.4), peso=(-0.1, 0.0, 0.8))

    def cambios(self):
        return dict(variacion=dict(objetos=dict(meta=[0.5, self.a_los_lados, 0])))

    def guion(self):
        self.delante, self.pisada = 0, None
        yield from self.quieto(0.4, 'de pie')
        while True:
            self.empezar('andar')
            largo = 0.0
            while not self.lo_levantan():
                derecha = self.m.medidas['rumbo']['derecha']
                # cuanto más se tiene que girar, más corto es el paso: si no, daría vueltas alrededor de la meta
                quiere = 1.0 - 0.7 * min(1.0, abs(derecha) / 90.0)
                largo += max(-self.m.dt, min(self.m.dt, quiere - largo))
                self.marcha.avanzar(self.m.dt)
                self.postura.update(self.marcha.postura(largo))
                self.postura['cuello_giro'] = math.radians(max(-60.0, min(60.0, derecha)))
                self.motores['timon'] = -self.timon * self.m.q['cuello_giro']
                yield
            self.motores['timon'] = 0.0
            yield from self.levantar()

    def nota(self):
        return self.media('logrado')


class Buscar(Ir):
    """La comida está detrás: no la ve, y tiene que darse la vuelta.  Huele más cuanto más cerca."""
    nombre, titulo, escena = 'buscar', 'Buscar la comida que no ve', 'buscar'
    crece = dict(peso=(-0.1, 0.0, 0.8))

    def medir(self, m):
        super().medir(m)
        self.siente = {'olfato': {'comida': huele(m, 'meta', lejos=4.0)}}


# ====================================================================== sentado sin correa
class Tronco(Ofrecida):
    """Sin la correa de la silla.  Alguien lo inclina y lo suelta, y tiene que volver a ponerse derecho."""
    nombre, titulo = 'tronco', 'Sentarse erguido'
    aprende, sujeta = CORREA, CABEZA
    segundos, aprobado, depende = 60.0, 0.7, True
    adelante, de_lado, cada = 16.0, 8.0, 5.0            # cuántos grados lo inclinan, y cada cuántos segundos
    crece = dict(adelante=(4.0, 28.0, 8.0), de_lado=(2.0, 16.0, 0.0), sin_cuello=[False, True])

    def guion(self):
        self.ofrecer([0.9, 0.0, 1.3])
        while True:
            # siempre hacia delante: hacia atrás lo sostendría el respaldo
            a, b = float(self.rng.uniform(0.6, 1.0)) * self.adelante, float(self.rng.uniform(-1.0, 1.0)) * self.de_lado
            self.tomadas = {n: 1.0 for n in CORREA}
            yield from self.ir(rad(tronco=a, tronco_lado=b), 0.8, 'lo inclinan')
            self.tomadas = {}
            yield from self.ir(rad(tronco=0, tronco_lado=0), 0.9, 'volver')
            yield from self.quieto(self.cada - 1.7, 'derecho')

    def medir(self, m):
        if self.fase == 'derecho' and self.en_fase > 0.3:
            self.va_bien(m.medidas['tronco']['logrado'] > 0)
            self.apuntar('derecho', m.medidas['tronco']['logrado'])
            self.apuntar('adelante_grados', m.medidas['tronco']['adelante'])

    def nota(self):
        return self.media('derecho')


# ====================================================================== acostado
class Dormir(Leccion):
    """Acostado en una colchoneta.  A oscuras y con sueño tiene que dormirse, y con luz y descansado, estar despierto.

    Cuenta la peor de las dos cosas: ni un cuerpo inerte ni uno que no duerme nunca pasan de cero."""
    nombre, titulo, escena = 'dormir', 'Dormir de noche y despertar de día', 'acostado'
    reposo = {}
    segundos, aprobado, situaciones = 240.0, 0.8, 1
    dura, tarda = 60.0, 25.0                           # lo que dura cada noche y cada día, y lo que se le da para cambiar
    crece = dict(dura=(30.0, None, 60.0))

    def preparar(self):
        self.segundos = 4.0 * self.dura

    def guion(self):
        self.siente['postura'] = {'tipo': 'tumbado'}
        while True:
            self.luz, self.sueno = 0.0, 0.9
            yield from self.quieto(self.dura, 'noche')
            self.luz, self.sueno = 1.0, 0.1
            yield from self.quieto(self.dura, 'dia')

    def notar(self, accion):
        vigilia = (accion.get('animo') or {}).get('vigilia')
        if self.en_fase > self.tarda:
            if self.fase == 'noche':
                self.apuntar('dormido_de_noche', vigilia is None or vigilia < 0.5)
            else:
                self.apuntar('despierto_de_dia', vigilia is not None and vigilia >= 0.5)

    def nota(self):
        return min(self.media('dormido_de_noche'), self.media('despierto_de_dia'))


# toda clase de este archivo que tenga nombre es una lección: no hay que apuntarla en ningún otro sitio
LECCIONES = {c.nombre: c for c in list(globals().values()) if isinstance(c, type) and vars(c).get('nombre')}
