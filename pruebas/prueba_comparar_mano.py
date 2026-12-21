"""Pruebas del análisis de P14. Ejecutar con python pruebas/prueba_comparar_mano.py."""
import json
from pathlib import Path
import sys
import tempfile
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from estudios.aprendizaje.comparar_mano import comparar


class PruebaPar(unittest.TestCase):
    def setUp(self):
        temporal = tempfile.TemporaryDirectory()
        self.addCleanup(temporal.cleanup)
        self.datos = Path(temporal.name)
        self.escribir('con', [1200, 2399])
        self.escribir('aco', [1345, 1346])

    def escribir(self, nombre, gotas, linea=1):
        acoplado = nombre == 'aco'
        op = dict(linea=str(linea), gotas='con' if acoplado else '', desfase='7.3')
        x = np.zeros((3600, 5), np.float32)
        x[gotas, 2] = 1
        x[:1200, 0] = 0.25 if acoplado else 0.5
        x[2400:, 0] = 0.5 if acoplado else 1.0
        x[2400:, 1] = 0.125 if acoplado else 0.25
        filas = [dict(minuto=i, mano=float(b[:, 0].mean()), control=float(b[:, 1].mean()), gotas=int(b[:, 2].sum()))
                 for i, b in enumerate(np.split(x, 3), 1)]
        sesion = dict(modo='azar' if acoplado else 'contingente', op=op, minutos=1, filas=filas,
                      gotas=len(gotas), escala=0.1, etiqueta='0')
        (self.datos / f'{nombre}.json').write_text(json.dumps(sesion), encoding='utf-8')
        np.savez(self.datos / f'{nombre}.npz', X=x, gotas=gotas, dt=50)

    def test_descuenta_ambas_bases_y_verifica_el_desfase_circular(self):
        r = comparar('con', 'aco', self.datos, exigir_trazas=True)
        self.assertTrue(r['trazas'])
        self.assertAlmostEqual(r['contraste'], 0.125)

    def test_mismo_numero_pero_instantes_incorrectos(self):
        self.escribir('aco', [1346, 1347])
        with self.assertRaisesRegex(ValueError, 'desfase'):
            comparar('con', 'aco', self.datos)

    def test_sesion_incompleta(self):
        for nombre in ('con', 'aco'):
            self.escribir(nombre, [1200], linea=2)
        with self.assertRaisesRegex(ValueError, 'minutos'):
            comparar('con', 'aco', self.datos)

    def test_falta_una_traza(self):
        (self.datos / 'aco.npz').unlink()
        with self.assertRaises(FileNotFoundError):
            comparar('con', 'aco', self.datos)

    def test_historico_sin_trazas(self):
        for nombre in ('con', 'aco'):
            (self.datos / f'{nombre}.npz').unlink()
        self.assertFalse(comparar('con', 'aco', self.datos)['trazas'])
        with self.assertRaises(FileNotFoundError):
            comparar('con', 'aco', self.datos, exigir_trazas=True)


if __name__ == '__main__':
    unittest.main()
