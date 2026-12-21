"""Comprobar el tiempo de llegada de gotas y la corrección del arranque."""
from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'estudios/aprendizaje'))
import p108_control_positivo as p
from p106_senal import alrededor


class PruebaControl(unittest.TestCase):
    def test_decision_despues_del_tic(self):
        fondo, respuesta = np.zeros(2), np.ones((40, 2))
        m = p.mensajes([40, p.ENTRENA-2], fondo, respuesta)['original']
        np.testing.assert_array_equal(m[:41], 0)
        np.testing.assert_array_equal(m[41:81], 1)
        np.testing.assert_array_equal(m[81:-1], 0)
        np.testing.assert_array_equal(m[-1], 1)
        g = np.array([3, 40, p.ENTRENA-2]) + p.PRE
        self.assertEqual(alrededor(m, g), (1, 0, 1))

    def test_media_corregida_de_mensaje_constante(self):
        m = p.mensajes([], np.array([0.25, 0.75]), np.zeros((40, 2)))['corregido']
        np.testing.assert_array_equal(m[0], [0.25, 0.75])
        np.testing.assert_allclose(m[1:], 0, atol=1e-13)

    def test_diana_y_refractario(self):
        ex = np.zeros((p.ENTRENA, 160))
        ex[[10, 65, 70, 130], 2:4] = 1
        ex[300, 6:8] = 10
        np.testing.assert_array_equal(p.calendario(ex), [10, 70, 130])

    def test_patron_usa_solo_controles(self):
        d = dict(meta=dict(modo='acoplado', mensaje='original'),
                 gotas=np.array([p.PRE + 19]), traza=np.zeros((p.ENTRENA, 4, 2)))
        d['traza'][20:60, 1, 0] = 0.5
        fondo, respuesta, n = p.patron([d])
        self.assertEqual(n, 1)
        np.testing.assert_array_equal(fondo, 0)
        np.testing.assert_array_equal(respuesta[:, 0], 0.5)
        d['meta']['modo'] = 'contingente'
        with self.assertRaises(ValueError):
            p.patron([d])


if __name__ == '__main__':
    unittest.main()
