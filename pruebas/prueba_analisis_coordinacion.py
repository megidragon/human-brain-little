# -*- coding: utf-8 -*-
"""Pruebas de los análisis fuera del motor de docs/coordinacion/claude: el mensaje centrado, la exploración regenerada
a partir de la semilla y los jueces del premio.  Solo NumPy; no simulan ningún cerebro.

    python3 pruebas/prueba_analisis_coordinacion.py
"""
from collections import deque
import io
import json
import math
from contextlib import redirect_stdout
from pathlib import Path
import sys
import tempfile
import unittest

import numpy as np

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / 'docs' / 'coordinacion' / 'claude'))
import centrado_mensaje as cm  # noqa: E402
import exploracion_semilla as es  # noqa: E402
import p106_exploracion as pe  # noqa: E402
import premio_giro as pg  # noqa: E402
import control_positivo_criterio as cp  # noqa: E402
import p107_prediccion as pp  # noqa: E402

DATOS = RAIZ / 'estudios' / 'aprendizaje' / 'datos'


class Mensaje(unittest.TestCase):
    def test_solo_las_subidas_y_con_saturacion(self):
        np.testing.assert_allclose(cm.mensaje(np.array([-1.0, 0.0, 0.5, 1.5])), [0.0, 0.0, 0.5, 0.75])

    def test_la_media_empieza_en_cero_y_solo_mira_atras(self):
        rng = np.random.default_rng(0)
        m = rng.random(400)
        a = 1.0 - math.exp(-cm.DT / 60.0)
        b = cm.media_causal(m, 60.0)
        self.assertEqual(b[0], 0.0)
        self.assertAlmostEqual(b[1], a * m[0])
        self.assertAlmostEqual(b[2], a * m[1] + (1 - a) * a * m[0])
        otro = m.copy()
        otro[150:] = rng.random(250) * 10                 # cambiar el presente y el futuro no cambia la media hasta ese tic
        for tau, corregida in ((60.0, False), (60.0, True), (5.0, False), (math.inf, False)):
            np.testing.assert_array_equal(cm.media_causal(otro, tau, corregida)[:151], cm.media_causal(m, tau, corregida)[:151])

    def test_es_la_media_de_p106(self):
        """La misma cuenta que Mensaje.__call__ de p106_pares.py: se aplica m - media y luego media += alfa · (m - media)."""
        m = np.random.default_rng(1).random(600)
        alfa, media, aplicado = -math.expm1(-0.05 / 60.0), 0.0, []
        for v in m:
            aplicado.append(v - media)
            media += alfa * (v - media)
        np.testing.assert_allclose(cm.centrar(m, 60.0), aplicado, atol=1e-14)

    def test_mensaje_constante(self):
        m = np.full(3000, 0.3)
        a = 1.0 - math.exp(-cm.DT / 60.0)
        np.testing.assert_allclose(cm.centrar(m, 60.0), 0.3 * (1 - a) ** np.arange(3000))        # el arranque en frío
        c = cm.centrar(m, 60.0, corregida=True)
        self.assertEqual(c[0], 0.3)
        np.testing.assert_allclose(c[1:], 0.0, atol=1e-12)                                       # corregida: centrado desde el segundo tic

    def test_tau_infinito_es_la_media_acumulada(self):
        m = np.random.default_rng(2).random(50)
        b = cm.media_causal(m, math.inf)
        self.assertEqual(b[0], 0.0)
        np.testing.assert_allclose(b[1:], [m[:k].mean() for k in range(1, 50)])

    def test_un_mensaje_constante_escribe_el_paseo_y_centrado_no(self):
        X = np.random.default_rng(3).standard_normal((2000, 12))
        m = np.full(2000, 0.2)
        self.assertAlmostEqual(cm.cos(cm.escrito(m, X), X.sum(0)), 1.0)
        np.testing.assert_allclose(cm.escrito(cm.centrar(m, 60.0, True), X), 0.2 * X[0], atol=1e-9)

    def test_suma_y_recorte(self):
        rng = np.random.default_rng(4)
        X, m = rng.standard_normal((500, 6)), rng.random(500) * 0.1
        w, toco = cm.con_recorte(m, X, -3.0, 2.0)
        np.testing.assert_allclose(w, cm.PASO * cm.escrito(m, X))                                # sin tocar el tope son lo mismo
        self.assertEqual(toco, 0)
        w, toco = cm.con_recorte(np.ones(500), np.ones((500, 6)), -3.0, 2.0)                     # con tope, no
        np.testing.assert_array_equal(w, 2.0)
        self.assertEqual(toco, 6)
        w, _ = cm.con_recorte(np.ones(500), -np.ones((500, 6)), -3.0, 2.0)
        np.testing.assert_array_equal(w, -3.0)

    def test_pesos_por_variantes_y_hemisferios(self):
        rng = np.random.default_rng(5)
        m2, E = rng.random((300, 2)) * 0.2, rng.standard_normal((300, 8))
        hemi = np.tile([0, 1], 4)
        w, suma = cm.pesos(cm.variantes(m2), E, hemi, -3.0, 2.0)
        self.assertEqual(w.shape, (3, 8))
        for h in (0, 1):
            np.testing.assert_allclose(suma[0][hemi == h], cm.PASO * cm.escrito(m2[:, h], E[:, hemi == h]))
            np.testing.assert_allclose(w[1][hemi == h], cm.con_recorte(cm.centrar(m2[:, h], 60.0), E[:, hemi == h], -3.0, 2.0)[0])
            np.testing.assert_allclose(w[2][hemi == h], cm.con_recorte(cm.centrar(m2[:, h], 60.0, True), E[:, hemi == h], -3.0, 2.0)[0])


class Exploracion(unittest.TestCase):
    def test_reproduce_la_traza_versionada(self):
        tr = np.load(DATOS / 'p95_tr_traza.npy').astype(np.float64)
        self.assertEqual(tr[0, 0], 102050.0)
        m = es.exploracion(1, 102000, len(tr), es.CLAVE_MAPA, s=0.7)
        self.assertLess(np.abs(m - tr[:, 3:]).max(), 1e-6)                                       # el redondeo de 32 bits
        otra = es.exploracion(2, 102000, 2000, es.CLAVE_MAPA, s=0.7)
        self.assertGreater(np.abs(otra - tr[:2000, 3:]).max(), 0.5)

    def test_arranca_en_cero_y_depende_del_reloj(self):
        a = es.exploracion(7, 102000, 400, es.CLAVE_MAPA, s=0.7)
        np.testing.assert_array_equal(a[:5], 0.0)                                                # hasta el primer empujón, a los 250 ms
        self.assertTrue(a[5].any())
        np.testing.assert_array_equal(a, es.exploracion(7, 102000, 400, es.CLAVE_MAPA, s=0.7))
        self.assertGreater(np.abs(a - es.exploracion(7, 222000, 400, es.CLAVE_MAPA, s=0.7)).max(), 0.1)

    def test_mapa_y_tono_usan_siembras_distintas(self):
        zona = np.repeat(np.arange(80), 2)
        self.assertGreater(np.abs(es.exploracion(1, 102000, 400, zona) - es.exploracion(1, 102000, 400, zona, mapa=False)).max(), 0.1)

    def test_lo_comun_a_los_dos_hemisferios(self):
        m = es.exploracion(3, 102000, 12000, es.CLAVE_MAPA)
        r = np.corrcoef(m[400:, 0::2].ravel(), m[400:, 1::2].ravel())[0, 1]
        self.assertAlmostEqual(r, 0.9, delta=0.03)

    def test_un_premio_que_depende_de_lo_explorado_destaca_entre_semillas_ajenas(self):
        E = es.exploracion(5, 102000, 6000, es.CLAVE_MAPA, s=0.7)
        hemi = np.tile([0, 1], 80)
        grupos = {'esa': np.arange(160) // 2 == 3, 'otras': np.arange(160) // 2 > 40}
        propio = (E[:, 6] > np.percentile(E[:, 6], 90)).astype(float)                            # gotas cuando una conexión está alta
        m = np.stack([propio, propio], 1)
        r = es.frente_a_otras_semillas({'m': m - m.mean(0)}, 5, 102000, es.CLAVE_MAPA, hemi, grupos, s=0.7, otras=40)
        self.assertEqual(r['m', 'esa'][0], 100.0)
        self.assertEqual(r['m', 'esa'][1], 100.0)
        self.assertGreater(r['m', 'esa'][2], 5.0)
        self.assertLess(r['m', 'otras'][2], 3.0)
        W = (np.roll(m - m.mean(0), 8, 0)[:, hemi] * E).sum(0)                                   # la cuenta por Fourier es la directa
        F = np.fft.irfft(np.fft.rfft(E, axis=0) * np.conj(np.fft.rfft(m - m.mean(0), axis=0))[:, hemi], n=6000, axis=0)
        np.testing.assert_allclose(F[8], W, atol=1e-9)

    def test_quitar_el_paseo(self):
        rng = np.random.default_rng(6)
        paseo, otro = rng.standard_normal(40), rng.standard_normal(40)
        otro -= otro @ paseo / (paseo @ paseo) * paseo
        r, a = es.resto(0.3 * paseo + otro, paseo)
        self.assertAlmostEqual(a, 0.3)
        np.testing.assert_allclose(r, otro, atol=1e-12)


class AuditoriaP106(unittest.TestCase):
    """Con un ensayo fabricado en el formato de p106_pares.py a partir de la traza versionada (semilla 1)."""

    def fabricar(self, carpeta, cambiar=False, centrado=False):
        tr = np.load(DATOS / 'p95_tr_traza.npy').astype(np.float64)[:2400]
        dop = tr[:, 1:3][:, ::-1] if cambiar else tr[:, 1:3]
        m = cm.mensaje(dop)
        media = np.stack([cm.media_causal(m[:, h], 60.0) for h in (0, 1)], 1)
        aplicado = m - media if centrado else m
        E = tr[:, 3:]                                           # la exploración grabada por el motor, no la regenerada
        hemi = pe.HEMI['mapa'] if not cambiar else 1 - pe.HEMI['mapa']
        w, fotos = np.zeros(160), [np.zeros(160)]
        for i in range(2400):
            w = np.clip(w + 0.025 * aplicado[i, hemi] * E[i], -3.0, 2.0)
            if (i + 1) % 1200 == 0:
                fotos.append(w.copy())
        meta = dict(semilla=1, t0_ms=42000, fases_tics=[1200, 2400, 200, 1200], modo='contingente', mensaje='centrado' if centrado else 'original',
                    memoria=dict(explora_mapa=0.7, explora_s=5.0))
        ruta = Path(carpeta) / 'ensayo.npz'
        np.savez(ruta, meta=json.dumps(meta), vigilia=np.ones(5000), gotas=np.array([1300, 1500]), mapa=np.array(fotos),
                 tono=np.zeros((3, 58)), traza=np.stack([dop, m, media, aplicado], 1))
        return ruta

    def test_rehace_el_mapa_con_la_exploracion_regenerada(self):
        with tempfile.TemporaryDirectory() as carpeta:
            for centrado in (False, True):
                d = pe.leer(self.fabricar(carpeta, centrado=centrado))
                E = pe.exploraciones(d)
                self.assertEqual(E['mapa'].shape, (2400, 160))
                self.assertEqual(E['tono'].shape, (2400, 58))
                f = pe.rehacer(d['traza'][:, 3], E['mapa'], pe.HEMI['mapa'], -3.0, 2.0)
                self.assertEqual(f.shape, d['mapa'].shape)
                self.assertLess(np.abs(f - d['mapa']).max(), 1e-5)                               # la traza está en 32 bits
                self.assertGreater(np.abs(pe.rehacer(d['traza'][:, 3][:, ::-1], E['mapa'], pe.HEMI['mapa'], -3.0, 2.0) - d['mapa']).max(), 0.05)

    def test_el_informe_avisa_si_los_hemisferios_van_cambiados(self):
        pierna = np.zeros(160, bool)
        pierna[:72] = True
        with tempfile.TemporaryDirectory() as carpeta:
            for cambiar in (False, True):
                salida = io.StringIO()
                with redirect_stdout(salida):
                    pe.informe(self.fabricar(carpeta, cambiar=cambiar), pierna, otras=5)
                self.assertEqual('ojo: para este valor' in salida.getvalue(), cambiar)

    def test_rechaza_otra_exploracion_o_vigilia_baja(self):
        with tempfile.TemporaryDirectory() as carpeta:
            d = pe.leer(self.fabricar(carpeta))
            d['meta']['memoria']['explora_s'] = 8.0
            with self.assertRaises(ValueError):
                pe.exploraciones(d)
            d['meta']['memoria']['explora_s'] = 5.0
            d['vigilia'][2000] = 0.7
            with self.assertRaises(ValueError):
                pe.exploraciones(d)


def trayectoria(av, giro, rumbo0=0.0):
    """Posiciones como Mundo._mover: primero gira y luego avanza en el rumbo nuevo."""
    rumbo = rumbo0 + np.concatenate([[0.0], np.cumsum(giro)])
    psi = np.radians(rumbo[1:])
    x = np.concatenate([[0.0], np.cumsum(-np.sin(psi) * av)])
    z = np.concatenate([[0.0], np.cumsum(np.cos(psi) * av)])
    return x, z, rumbo, np.asarray(av, float)


class Jueces(unittest.TestCase):
    def test_en_linea_recta_los_tres_pagan_lo_mismo(self):
        v = pg.ventanas(*trayectoria(np.full(400, 0.025), np.zeros(400), rumbo0=30.0))
        for juez in ('p95', 'inicio', 'eje', 'cuerda', 'camino'):
            np.testing.assert_allclose(v[juez][79:], 2.0, atol=1e-9)
        np.testing.assert_allclose(v['p95'][:79], 0.025 * np.arange(1, 80))                      # la ventana se va llenando

    def test_en_circulo_p95_paga_entero_y_el_del_inicio_no(self):
        radio = 2 * pg.CADERA_LAT / pg.K_GIRO                                                    # la marcha de un solo pie
        paso, giro = 0.74 * pg.TIC, math.degrees(0.74 * pg.TIC / radio)
        v = pg.ventanas(*trayectoria(np.full(400, paso), np.full(400, giro)))
        np.testing.assert_allclose(v['p95'][79:], 80 * paso)
        esperado = paso * np.cos(np.radians(giro * np.arange(1, 81))).sum()
        np.testing.assert_allclose(v['inicio'][79:], esperado, atol=1e-9)
        self.assertLess(esperado, 0.0)                                                           # 236° en 4 s: acaba detrás de donde miraba
        theta = math.radians(80 * giro)
        self.assertAlmostEqual(esperado / (80 * paso), math.sin(theta) / theta, delta=0.03)
        np.testing.assert_allclose(v['giro'][79:], 80 * giro)

    def test_el_vaiven_y_el_giro_en_el_sitio_no_pagan(self):
        vaiven = np.tile([0.02, 0.02, -0.02, -0.02], 100)
        v = pg.ventanas(*trayectoria(vaiven, np.zeros(400)))
        np.testing.assert_allclose(v['p95'][79:], 0.0, atol=1e-12)
        np.testing.assert_allclose(v['camino'][79:], 1.6)
        v = pg.ventanas(*trayectoria(np.zeros(400), np.full(400, 4.0)))
        for juez in ('p95', 'inicio', 'eje', 'cuerda'):
            np.testing.assert_allclose(v[juez], 0.0, atol=1e-12)

    def test_hacia_atras_no_paga(self):
        v = pg.ventanas(*trayectoria(np.full(400, -0.01), np.zeros(400)))
        np.testing.assert_allclose(v['p95'][79:], -0.8)
        np.testing.assert_allclose(v['inicio'][79:], -0.8)
        np.testing.assert_allclose(v['cuerda'][79:], 0.8)

    def test_el_liston_es_el_de_p106(self):
        """La misma cuenta que el bucle de p106_pares.py, con sus colas."""
        av = np.random.default_rng(8).standard_normal(3000) * 0.02 + 0.002
        ventana, historia, supera, gotas, espera = deque(maxlen=80), deque(maxlen=1200), [], [], 0
        for k in range(av.size):
            ventana.append(av[k])
            x = sum(ventana)
            espera = max(0, espera - 1)
            if k >= 1200:
                if x > 0 and x > np.percentile(np.fromiter(historia, float), 85):
                    supera.append(k)
                    if espera == 0:
                        gotas.append(k)
                        espera = 60
            historia.append(x)
        v = pg.ventanas(*trayectoria(av, np.zeros(av.size)))
        s, g = pg.juzgar(v['p95'])
        np.testing.assert_array_equal(s, supera)
        np.testing.assert_array_equal(g, gotas)
        self.assertGreater(len(gotas), 5)
        self.assertGreaterEqual(np.diff(g).min(), 60)


class ControlPositivo(unittest.TestCase):
    def test_corregido_es_el_centrado_con_arranque_corregido(self):
        m = np.random.default_rng(3).random((400, 3))
        esperado = np.stack([cm.centrar(m[:, j], 60.0, corregida=True) for j in range(3)], 1)
        np.testing.assert_allclose(cp.corregido(m), esperado, atol=1e-12)

    def test_calendario_respeta_la_espera_y_el_umbral(self):
        marca = np.sin(np.arange(2000) / 40.0)
        g = cp.calendario(marca, 90, 60)
        self.assertTrue(np.all(np.diff(g) >= 60))
        self.assertTrue(np.all(marca[g] > np.percentile(marca, 90)))

    def test_mensaje_pone_la_respuesta_en_el_tic_siguiente_y_recorta_al_final(self):
        fondo, resp = np.array([0.1, 0.2]), np.ones((40, 2))
        m = cp.mensaje(np.array([10, 95]), fondo, resp, marcas=100)
        np.testing.assert_allclose(m[10], fondo)
        np.testing.assert_allclose(m[11:51], 1.0)
        np.testing.assert_allclose(m[51], fondo)
        np.testing.assert_allclose(m[96:], 1.0)

    def test_pesos_coincide_con_la_regla_rehecha(self):
        rng = np.random.default_rng(5)
        E, M = rng.standard_normal((300, 160)), 0.1 * rng.random((300, 1, 2))
        w = cp.pesos(M, E)[0]
        esperado = pe.rehacer(M[:, 0], E, pe.HEMI['mapa'], *pe.TOPES['mapa'])[-1]
        np.testing.assert_allclose(w[0], esperado[0::2], atol=1e-12)
        np.testing.assert_allclose(w[1], esperado[1::2], atol=1e-12)

    def test_z_y_primero_reconocen_a_la_diana(self):
        w = np.zeros((2, 80))
        w[:, ::2] = 0.1
        w[:, cp.PAR] = 2.0
        self.assertTrue(cp.primero(w))
        self.assertGreater(cp.z(w.mean(0)), 10)
        w[1, 7] = 3.0
        self.assertFalse(cp.primero(w))


class PrediccionRecarga(unittest.TestCase):
    def test_pendiente_recupera_una_relacion_conocida_y_no_inventa_otra(self):
        rng = np.random.default_rng(7)
        p = np.convolve(rng.standard_normal(6000), np.ones(80) / 80, 'same')
        b, s, pct = pp.pendiente(2.5 * p + 0.01 * rng.standard_normal(6000), p)
        self.assertAlmostEqual(b, 2.5, delta=0.05)
        self.assertGreater(pct, 99)
        b, s, pct = pp.pendiente(np.convolve(rng.standard_normal(6000), np.ones(80) / 80, 'same'), p)
        self.assertLess(abs(b), 3 * s)


if __name__ == '__main__':
    unittest.main()
