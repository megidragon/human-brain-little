"""Pruebas de las medidas de marcha con trayectorias sintéticas. Ejecutar con python pruebas/prueba_medidas_marcha.py.

Solo necesitan NumPy. La última clase compara el convenio de signos con el mundo de entrenamiento y se salta si
ese mundo no se puede importar (pide Numba)."""
import math
from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from estudios.aprendizaje.medidas_marcha import (clasificar, dif_angular, medir, por_ventanas,  # noqa: E402
                                                 trayectoria_de_avance)

TIC = 0.05


def andar(avance, giro, rumbo0=0.0, x0=0.0, z0=0.0):
    """Trayectoria de un cuerpo que en cada tic gira `giro` grados y avanza `avance` metros (series o constantes)."""
    avance, giro = np.broadcast_arrays(np.asarray(avance, float), np.asarray(giro, float))
    rumbo = (rumbo0 + np.cumsum(giro) + 180.0) % 360.0 - 180.0          # acotado, como Mundo.yaw
    x, z, rumbo = trayectoria_de_avance(avance, rumbo, x0, z0, rumbo0)
    return np.arange(x.size) * TIC, x, z, rumbo


class Recta(unittest.TestCase):
    def test_diez_metros_de_frente(self):
        m = medir(*andar(np.full(200, 0.05), 0.0))
        for k in ('longitud_m', 'desplazamiento_m', 'avance_eje_m', 'avance_rumbo_m', 'adelante_m'):
            self.assertAlmostEqual(m[k], 10.0, msg=k)
        for k in ('deriva_lateral_m', 'atras_m', 'giro_neto_grados', 'giro_acumulado_grados'):
            self.assertAlmostEqual(m[k], 0.0, msg=k)
        self.assertAlmostEqual(m['duracion_s'], 10.0)
        self.assertAlmostEqual(m['longitud_m_min'], 60.0)
        self.assertAlmostEqual(m['rectitud'], 1.0)
        self.assertAlmostEqual(m['eficacia_eje'], 1.0)
        self.assertEqual(m['radio_giro_m'], math.inf)
        self.assertEqual(clasificar(m), 'marcha_dirigida')

    def test_el_convenio_del_rumbo(self):
        # rumbo 0 mira a +z; rumbo 90, a -x; girar a la derecha sube el rumbo y la derecha de rumbo 0 es -x
        t, x, z, r = andar(np.full(20, 0.1), 0.0, rumbo0=0.0)
        self.assertAlmostEqual(z[-1], 2.0)
        self.assertAlmostEqual(x[-1], 0.0)
        t, x, z, r = andar(np.full(20, 0.1), 0.0, rumbo0=90.0)
        self.assertAlmostEqual(x[-1], -2.0)
        self.assertAlmostEqual(z[-1], 0.0, places=9)
        m = medir(t, x, z, np.zeros_like(t))                # anda hacia -x mirando a +z: de lado, a su derecha
        self.assertAlmostEqual(m['deriva_lateral_m'], 2.0)
        self.assertAlmostEqual(m['avance_eje_m'], 0.0, places=9)
        self.assertAlmostEqual(m['avance_rumbo_m'], 0.0, places=9)

    def test_no_depende_del_origen_ni_del_rumbo_inicial(self):
        a = medir(*andar(np.full(100, 0.03), 1.0))
        b = medir(*andar(np.full(100, 0.03), 1.0, rumbo0=137.0, x0=20.0, z0=-34.0))
        for k in ('longitud_m', 'desplazamiento_m', 'avance_eje_m', 'deriva_lateral_m', 'giro_neto_grados', 'rectitud'):
            self.assertAlmostEqual(a[k], b[k], places=9, msg=k)


class Retroceso(unittest.TestCase):
    def test_andar_hacia_atras_no_cuenta_como_avance(self):
        m = medir(*andar(np.full(200, -0.05), 0.0))
        self.assertAlmostEqual(m['longitud_m'], 10.0)        # el camino recorrido no distingue el sentido
        self.assertAlmostEqual(m['avance_eje_m'], -10.0)
        self.assertAlmostEqual(m['avance_rumbo_m'], -10.0)
        self.assertAlmostEqual(m['atras_m'], 10.0)
        self.assertAlmostEqual(m['adelante_m'], 0.0)
        self.assertAlmostEqual(m['eficacia_eje'], -1.0)
        self.assertEqual(clasificar(m), 'retroceso')

    def test_ir_y_volver(self):
        m = medir(*andar(np.r_[np.full(100, 0.05), np.full(100, -0.05)], 0.0))
        self.assertAlmostEqual(m['longitud_m'], 10.0)
        self.assertAlmostEqual(m['desplazamiento_m'], 0.0, places=9)
        self.assertAlmostEqual(m['avance_rumbo_m'], 0.0, places=9)
        self.assertAlmostEqual(m['adelante_m'], 5.0)
        self.assertAlmostEqual(m['atras_m'], 5.0)
        self.assertAlmostEqual(m['rectitud'], 0.0, places=9)
        self.assertEqual(clasificar(m), 'errante')


class Circulo(unittest.TestCase):
    def test_una_vuelta_cerrada_a_la_derecha(self):
        n, paso = 720, 0.02                                  # 0,5 grados por tic: cruza el corte de +-180
        m = medir(*andar(np.full(n, paso), 360.0 / n))
        radio = n * paso / (2 * math.pi)
        self.assertAlmostEqual(m['longitud_m'], n * paso)
        self.assertAlmostEqual(m['avance_rumbo_m'], n * paso)   # la medida de p95 cuenta el círculo entero
        self.assertLess(m['desplazamiento_m'], 1e-9)
        self.assertLess(abs(m['avance_eje_m']), 1e-9)
        self.assertAlmostEqual(m['giro_neto_grados'], 360.0)
        self.assertAlmostEqual(m['giro_acumulado_grados'], 360.0)
        self.assertAlmostEqual(m['vueltas'], 1.0)
        self.assertAlmostEqual(m['radio_giro_m'], radio)
        self.assertLess(m['rectitud'], 1e-9)
        self.assertEqual(clasificar(m), 'circulos')

    def test_tres_vueltas_a_la_izquierda(self):
        m = medir(*andar(np.full(2160, 0.02), -0.5, rumbo0=170.0))
        self.assertAlmostEqual(m['giro_neto_grados'], -1080.0)
        self.assertAlmostEqual(m['vueltas'], -3.0)
        self.assertLess(m['desplazamiento_m'], 1e-9)
        self.assertEqual(clasificar(m), 'circulos')

    def test_media_vuelta_acaba_detras_y_a_un_lado(self):
        n, paso = 360, 0.02
        m = medir(*andar(np.full(n, paso), 0.5))
        radio = n * paso / math.pi
        self.assertAlmostEqual(m['desplazamiento_m'], 2 * radio, places=3)
        self.assertAlmostEqual(m['deriva_lateral_m'], 2 * radio, places=3)   # gira a la derecha: acaba a su derecha
        self.assertAlmostEqual(m['avance_eje_m'], 0.0, places=1)
        self.assertEqual(clasificar(m), 'errante')


class SinAndar(unittest.TestCase):
    def test_giro_en_el_sitio(self):
        m = medir(*andar(np.zeros(1200), 0.9))               # tres vueltas en un minuto sin moverse del sitio
        self.assertEqual(m['longitud_m'], 0.0)
        self.assertEqual(m['desplazamiento_m'], 0.0)
        self.assertAlmostEqual(m['giro_neto_grados'], 1080.0)
        self.assertEqual(m['rectitud'], 0.0)
        self.assertEqual(m['eficacia_eje'], 0.0)
        self.assertEqual(m['radio_giro_m'], 0.0)
        self.assertEqual(clasificar(m), 'giro_en_el_sitio')

    def test_quietud(self):
        m = medir(*andar(np.zeros(1200), 0.0, rumbo0=-45.0))
        for k, v in m.items():
            if k not in ('muestras', 'duracion_s', 'radio_giro_m'):
                self.assertEqual(v, 0.0, msg=k)
        self.assertEqual(m['radio_giro_m'], math.inf)
        self.assertEqual(clasificar(m), 'quieto')

    def test_temblor_que_no_es_andar(self):
        rng = np.random.default_rng(0)
        m = medir(*andar(rng.normal(0.0, 0.0005, 1200), rng.normal(0.0, 0.02, 1200)))
        self.assertLess(m['longitud_m_min'], 1.0)
        self.assertEqual(clasificar(m), 'quieto')


class Angulos(unittest.TestCase):
    def test_cruce_del_corte(self):
        self.assertAlmostEqual(float(dif_angular(170.0, -170.0)), 20.0)
        self.assertAlmostEqual(float(dif_angular(-170.0, 170.0)), -20.0)
        self.assertAlmostEqual(float(dif_angular(350.0, 10.0)), 20.0)
        self.assertAlmostEqual(float(dif_angular(0.0, 720.0)), 0.0)
        t = np.arange(4) * TIC
        m = medir(t, np.zeros(4), np.zeros(4), [179.0, -179.0, 179.0, -179.0])
        self.assertAlmostEqual(m['giro_neto_grados'], 2.0)
        self.assertAlmostEqual(m['giro_acumulado_grados'], 6.0)

    def test_el_rumbo_puede_venir_sin_acotar(self):
        t, x, z, r = andar(np.full(720, 0.02), 0.5)
        a, b = medir(t, x, z, r), medir(t, x, z, np.unwrap(r, period=360.0) + 720.0)
        for k in a:
            self.assertAlmostEqual(a[k], b[k], places=9, msg=k)

    def test_zigzag(self):
        giro = np.tile(np.r_[np.full(10, 3.0), np.full(10, -3.0)], 30)
        m = medir(*andar(np.full(giro.size, 0.03), giro))
        self.assertAlmostEqual(m['giro_neto_grados'], 0.0, places=9)
        self.assertAlmostEqual(m['giro_acumulado_grados'], 1800.0)
        self.assertGreater(m['rectitud'], 0.9)
        self.assertLess(m['rectitud'], 1.0)
        self.assertEqual(clasificar(m), 'marcha_dirigida')

    def test_giro_imposible_entre_muestras(self):
        t = np.arange(3) * TIC
        with self.assertRaisesRegex(ValueError, 'recolocado'):
            medir(t, np.zeros(3), np.zeros(3), [0.0, 5.0, 100.0], giro_max_grados_s=160.0)
        medir(t, np.zeros(3), np.zeros(3), [0.0, 5.0, 13.0], giro_max_grados_s=160.0)


class Objetivo(unittest.TestCase):
    def test_llega_y_se_para(self):
        t, x, z, r = andar(np.r_[np.full(100, 0.05), np.zeros(100)], 0.0)
        m = medir(t, x, z, r, objetivo=(0.0, 5.0), radio_llegada=0.5)
        self.assertAlmostEqual(m['distancia_inicial_m'], 5.0)
        self.assertAlmostEqual(m['distancia_final_m'], 0.0)
        self.assertAlmostEqual(m['progreso_objetivo_m'], 5.0)
        self.assertAlmostEqual(m['progreso_relativo'], 1.0)
        self.assertAlmostEqual(m['llegada_s'], 4.5, delta=TIC + 1e-9)       # el primer tic a menos de 0,5 m
        self.assertAlmostEqual(m['longitud_tras_llegar_m'], 0.5, delta=0.05 + 1e-9)

    def test_pasa_de_largo(self):
        t, x, z, r = andar(np.full(200, 0.05), 0.0)
        m = medir(t, x, z, r, objetivo=(0.0, 5.0))
        self.assertAlmostEqual(m['distancia_minima_m'], 0.0)
        self.assertAlmostEqual(m['distancia_final_m'], 5.0)
        self.assertAlmostEqual(m['progreso_objetivo_m'], 0.0)
        self.assertAlmostEqual(m['longitud_tras_llegar_m'], 5.5, delta=0.05 + 1e-9)

    def test_se_aleja_y_no_llega(self):
        t, x, z, r = andar(np.full(100, -0.05), 0.0)
        m = medir(t, x, z, r, objetivo=(0.0, 5.0))
        self.assertAlmostEqual(m['progreso_objetivo_m'], -5.0)
        self.assertAlmostEqual(m['progreso_relativo'], -1.0)
        self.assertIsNone(m['llegada_s'])
        self.assertIsNone(m['longitud_tras_llegar_m'])

    def test_un_circulo_alrededor_no_progresa(self):
        n = 720
        t, x, z, r = andar(np.full(n, 0.02), 360.0 / n)
        radio = n * 0.02 / (2 * math.pi)
        m = medir(t, x, z, r, objetivo=(-radio, 0.0))        # el centro del círculo
        self.assertAlmostEqual(m['progreso_objetivo_m'], 0.0, places=6)
        self.assertAlmostEqual(m['distancia_minima_m'], radio, delta=0.02)   # el polígono no está centrado del todo

    def test_empieza_encima(self):
        t, x, z, r = andar(np.zeros(10), 0.0)
        m = medir(t, x, z, r, objetivo=(0.0, 0.0))
        self.assertIsNone(m['progreso_relativo'])
        self.assertEqual(m['llegada_s'], 0.0)


class Ventanas(unittest.TestCase):
    def test_un_minuto_de_cada_cosa(self):
        avance = np.r_[np.full(1200, 0.02), np.zeros(1200), np.full(1200, 0.02), np.zeros(1200), np.full(1200, -0.02)]
        giro = np.r_[np.zeros(1200), np.zeros(1200), np.full(1200, 0.6), np.full(1200, 0.6), np.zeros(1200)]
        t, x, z, r = andar(avance, giro)
        filas = por_ventanas(t, x, z, r, 60.0)
        self.assertEqual([f['clase'] for f in filas], ['marcha_dirigida', 'quieto', 'circulos', 'giro_en_el_sitio', 'retroceso'])
        self.assertEqual([f['desde_s'] for f in filas], [0.0, 60.0, 120.0, 180.0, 240.0])
        self.assertAlmostEqual(sum(f['longitud_m'] for f in filas), medir(t, x, z, r)['longitud_m'])
        self.assertAlmostEqual(filas[2]['avance_eje_m'], 0.0, places=6)   # cada ventana, respecto a su propia partida

    def test_descarta_el_tramo_incompleto(self):
        t, x, z, r = andar(np.full(1500, 0.02), 0.0)
        self.assertEqual(len(por_ventanas(t, x, z, r, 60.0)), 1)
        self.assertEqual(por_ventanas(t[:100], x[:100], z[:100], r[:100], 60.0), [])

    def test_muestreo_cada_segundo(self):
        t, x, z, r = andar(np.full(1200, 0.02), 0.6)         # dos vueltas en un minuto
        a, b = medir(t, x, z, r), medir(t[::20], x[::20], z[::20], r[::20])
        self.assertAlmostEqual(a['giro_neto_grados'], b['giro_neto_grados'])
        self.assertAlmostEqual(a['desplazamiento_m'], b['desplazamiento_m'])
        self.assertAlmostEqual(a['longitud_m'], b['longitud_m'], delta=0.01 * a['longitud_m'])   # la cuerda acorta el arco


class Entradas(unittest.TestCase):
    def test_registros_invalidos(self):
        t = np.arange(3) * TIC
        cero = np.zeros(3)
        with self.assertRaisesRegex(ValueError, 'longitud'):
            medir(t, cero, cero, np.zeros(2))
        with self.assertRaisesRegex(ValueError, 'dos muestras'):
            medir([0.0], [0.0], [0.0], [0.0])
        with self.assertRaisesRegex(ValueError, 'creciente'):
            medir([0.0, 0.1, 0.1], cero, cero, cero)
        with self.assertRaisesRegex(ValueError, 'no finitos'):
            medir(t, [0.0, np.nan, 0.0], cero, cero)
        with self.assertRaisesRegex(ValueError, 'ventana'):
            por_ventanas(t, cero, cero, cero, 0.0)


try:
    from entrenamiento.mundo import TIC_S, Mundo
except ImportError as e:                                     # el mundo pide Numba para la vista
    Mundo, MOTIVO = None, str(e)


@unittest.skipIf(Mundo is None, 'no se puede importar entrenamiento.mundo')
class ConElMundo(unittest.TestCase):
    """El convenio del módulo es el de Mundo._mover: se mueve el cuerpo del mundo con un avance de los pies y un giro
    por tic puestos a mano, y las medidas tienen que coincidir con lo que el propio mundo dice."""

    def recorrer(self, avance_pies, giro, rumbo0):
        m = Mundo(1)
        m.libre = lambda x, z: True                          # campo abierto
        m.colocar(20.0, 34.0, rumbo0)
        reg, andado, de_frente = [(0.0, m.pos[0], m.pos[2], m.yaw)], 0.0, 0.0
        for k in range(len(avance_pies)):
            m.cin.avance, m.cin.giro_yaw = float(avance_pies[k]), float(giro[k])
            andado += m._mover()
            de_frente += m.v * TIC_S                          # lo que acumula p95_andar_premio.py
            reg.append(((k + 1) * TIC_S, m.pos[0], m.pos[2], m.yaw))
        return np.array(reg).T, andado, de_frente

    def test_longitud_avance_y_giro(self):
        rng = np.random.default_rng(3)
        n = 1200
        avance = 0.03 + 0.02 * np.sin(np.arange(n) / 40.0) + rng.normal(0.0, 0.01, n)
        avance[400:500] = -0.02                              # un tramo hacia atrás
        giro = np.clip(rng.normal(0.4, 2.0, n), -8.0, 8.0)   # deriva a la derecha, con el tope del mundo
        (t, x, z, r), andado, de_frente = self.recorrer(avance, giro, 150.0)
        m = medir(t, x, z, r, giro_max_grados_s=160.0)
        self.assertAlmostEqual(m['longitud_m'], andado, places=6)
        self.assertAlmostEqual(m['avance_rumbo_m'], de_frente, places=6)
        self.assertAlmostEqual(m['giro_neto_grados'], float(giro.sum()), places=6)
        self.assertGreater(m['atras_m'], 1.0)

    def test_reconstruir_la_posicion_con_el_avance_y_el_rumbo(self):
        # lo que haría falta guardar en p95 además de `av`: el rumbo de cada tic
        rng = np.random.default_rng(4)
        m = Mundo(1)
        m.libre = lambda x, z: True
        m.colocar(20.0, 34.0, -120.0)
        av, rumbo, pos = [], [], [(m.pos[0], m.pos[2])]
        for k in range(600):
            m.cin.avance, m.cin.giro_yaw = float(rng.normal(0.02, 0.03)), float(np.clip(rng.normal(0.0, 3.0), -8.0, 8.0))
            m._mover()
            av.append(m.v * TIC_S)
            rumbo.append(m.yaw)
            pos.append((m.pos[0], m.pos[2]))
        x, z, r = trayectoria_de_avance(av, rumbo, 20.0, 34.0, -120.0)
        np.testing.assert_allclose(np.c_[x, z], np.array(pos), atol=1e-9)
        self.assertEqual(r[0], -120.0)

    def test_girar_a_la_derecha_es_rumbo_creciente(self):
        (t, x, z, r), _, _ = self.recorrer(np.full(40, 0.05), np.full(40, 2.0), 0.0)
        m = medir(t, x, z, r)
        self.assertAlmostEqual(m['giro_neto_grados'], 80.0)
        self.assertGreater(m['avance_eje_m'], 0.0)
        self.assertGreater(m['deriva_lateral_m'], 0.0)


if __name__ == '__main__':
    if Mundo is None:
        print(f'aviso: sin el mundo de entrenamiento ({MOTIVO}); se saltan las pruebas de ConElMundo', file=sys.stderr)
    unittest.main()
