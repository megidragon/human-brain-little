"""Comprobaciones de los pares con premio. Solo requieren NumPy."""
import json
import math
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'estudios/aprendizaje'))
import p106_pares as p


class PruebaMensaje(unittest.TestCase):
    def setUp(self):
        self.d = np.array([0.0, -0.5, 0.5], np.float32)
        self.c = SimpleNamespace(t=50, q=SimpleNamespace(d_fasica=self.d),
                                 _mapa={'comp': np.array([2, 1, 2])},
                                 _expl={'comp': np.array([1, 2])},
                                 _mensaje=self.original)

    def original(self, comp):
        x = np.maximum(0.0, self.d[comp])
        return x / (x + 0.5)

    def test_media_previa_una_vez_por_tic(self):
        f = p.Mensaje(self.c, True)
        np.testing.assert_array_equal(f([1, 2]), [0, 0.5])
        np.testing.assert_array_equal(f([2, 1, 2]), [0.5, 0, 0.5])
        self.c.t += 50
        self.d[:] = 0.0
        anterior = 0.5 * (1 - math.exp(-0.05 / 60))
        np.testing.assert_allclose(f([2, 1]), [-anterior, 0])
        self.assertEqual(len(f.traza), 2)
        np.testing.assert_allclose(f.traza[1][2], [0, anterior])

    def test_control_identico_al_motor(self):
        f = p.Mensaje(self.c, False)
        for i in range(10):
            self.c.t += 50
            self.d[1] += 0.13
            for grupo in (self.c._mapa, self.c._expl):
                comp = grupo['comp']
                np.testing.assert_array_equal(f(comp), self.original(comp), strict=True)

    def test_detecta_hueco(self):
        f = p.Mensaje(self.c, True)
        f([1])
        self.c.t += 100
        with self.assertRaises(ValueError):
            f([1])


class PruebaGotas(unittest.TestCase):
    def test_extremos_desplazados_en_entrenamiento(self):
        self.assertEqual(p.desplazar([p.PRE, p.FIN - 600, p.FIN - 1]).tolist(),
                         [p.PRE, p.PRE + 599, p.PRE + 600])
        self.assertEqual(p.desplazar(np.array([], int)).size, 0)

    def test_fechas_invalidas(self):
        for g in ([p.PRE - 1], [p.FIN], [p.PRE, p.PRE], [1400, 1200], [1200.1]):
            with self.assertRaises(ValueError):
                p.desplazar(g)

    def test_rechazar_otro_par(self):
        con = dict(modo='contingente', semilla=1, mensaje='centrado')
        aco = dict(con, modo='acoplado')
        with tempfile.TemporaryDirectory() as d:
            ruta = Path(d) / 'con.npz'
            np.savez(ruta, meta=json.dumps(con), gotas=[p.PRE])
            self.assertEqual(p.calendario(ruta, aco), {p.PRE + p.DESFASE})
            for datos in (dict(aco, semilla=2), dict(aco, mensaje='original')):
                with self.assertRaises(ValueError):
                    p.calendario(ruta, datos)
            np.savez(ruta, meta=json.dumps(aco), gotas=[p.PRE])
            with self.assertRaises(ValueError):
                p.calendario(ruta, aco)


if __name__ == '__main__':
    unittest.main()
