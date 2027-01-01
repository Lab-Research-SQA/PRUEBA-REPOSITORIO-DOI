import unittest

from estadisticas import resumir


class TestResumir(unittest.TestCase):
    def test_valores(self):
        self.assertEqual(
            resumir([1, 2, 3, 6]),
            {"cantidad": 4, "media": 3, "mediana": 2.5, "minimo": 1, "maximo": 6},
        )

    def test_lista_vacia(self):
        with self.assertRaises(ValueError):
            resumir([])


if __name__ == "__main__":
    unittest.main()
