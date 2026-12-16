"""Tests unitarios de métricas (biblioteca estándar, sin dependencias externas)."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from limpieza import upload_data
from metricas import max_price_book, value_store


class TestMetricas(unittest.TestCase):
    def setUp(self):
        ruta_csv = Path(__file__).resolve().parents[1] / "data" / "sample.csv"
        self.ventas = upload_data(str(ruta_csv))

    def test_precio_maximo(self):
        self.assertAlmostEqual(max_price_book(self.ventas), 49.99, places=2)

    def test_valor_inventario(self):
        self.assertAlmostEqual(value_store(self.ventas), 149.93, places=2)


if __name__ == "__main__":
    unittest.main()
