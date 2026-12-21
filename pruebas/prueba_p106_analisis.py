"""Casos de control para la auditoría de marcha. Solo NumPy, sin simular."""
import json
from pathlib import Path
import sys
import tempfile
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'estudios/aprendizaje'))
import p106_analisis as a


class Auditoria(unittest.TestCase):
    def setUp(self):
        n = a.FIN + a.LAVADO + a.POST
        meta = {k: 1 for k in a.ENTORNO}
        meta.update(modo='contingente', mensaje='centrado', fases_tics=[a.PRE, a.ENTRENA, a.LAVADO, a.POST],
                    desfase_tics=a.DESFASE, tau_s=a.TAU, compresion_cuerpo=72, segundos=n*a.TIC,
                    desbordes=0, desbordes_iniciales=0)
        self.d = dict(meta=meta, t=np.arange(n+1)*a.TIC, x=np.zeros(n+1), z=np.arange(n+1)*0.01,
                      rumbo=np.zeros(n+1), av=np.full(n, 0.01), vigilia=np.ones(n), tono=np.zeros((6, 58)),
                      mapa=np.zeros((6, 160)), comps=np.array([45, 46]), traza=np.zeros((a.ENTRENA, 4, 2)),
                      supera=np.zeros(n, bool), gotas=np.array([a.PRE, a.PRE+60]))
        self.d['supera'][[a.PRE, a.PRE+59, a.PRE+60]] = True
        self.base = {k: v.copy() for k, v in self.d.items()}

    def auditar(self):
        a.auditar(self.d, self.base, 'centrado', 'contingente')

    def test_refractario(self):
        self.auditar()
        self.d['gotas'][1] -= 1
        with self.assertRaises(AssertionError):
            self.auditar()

    def test_media_corrupta(self):
        self.d['traza'][1, 2, 0] = 0.3
        with self.assertRaises(AssertionError):
            self.auditar()

    def test_base_distinta(self):
        self.base['av'][a.PRE-1] = 0.0
        with self.assertRaises(AssertionError):
            self.auditar()

    def test_control_y_coincidencias(self):
        acoplado = dict(self.d, gotas=a.desplazar(self.d['gotas']))
        self.assertEqual(a.controles(self.d, acoplado)[:3], [2, 0, 0])
        acoplado['gotas'][0] += 1
        with self.assertRaises(AssertionError):
            a.controles(self.d, acoplado)

    def test_geometria_incompatible(self):
        d = dict(self.d, meta=json.dumps(self.d['meta']))
        with tempfile.TemporaryDirectory() as carpeta:
            ruta = Path(carpeta) / 'prueba.npz'
            np.savez(ruta, **d)
            a.leer(ruta)
            d['z'][4] *= -1
            np.savez(ruta, **d)
            with self.assertRaises(AssertionError):
                a.leer(ruta)

    def test_recta_y_cosenos(self):
        r = a.medidas(self.d, 0, a.PRE)
        self.assertEqual(r['dirigidas'], 6)
        self.assertAlmostEqual(r['avance_rumbo_m_min'], 12)
        x = np.array([3, -4])
        self.assertEqual(a.coseno(x, -x), -1)
        self.assertIsNone(a.coseno(x, x*0))


if __name__ == '__main__':
    unittest.main()
