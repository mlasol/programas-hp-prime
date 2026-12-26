"""Pruebas de FACA: recorren el menú y comprueban resultados conocidos."""
import builtins
import contextlib
import importlib
import io
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "faca"))


def usar(*respuestas):
    """Abre FACA, teclea las respuestas y devuelve todo lo que muestra."""
    entradas = iter([str(r) for r in respuestas] + ["1", "16"])
    salida = io.StringIO()
    original = builtins.input
    builtins.input = lambda _="": next(entradas)
    sys.modules.pop("faca", None)
    try:
        with contextlib.redirect_stdout(salida):
            importlib.import_module("faca")
    finally:
        builtins.input = original
    return salida.getvalue()


class Faca(unittest.TestCase):
    def test_cuota_hipoteca(self):
        # 100000 a 30 años al 6 % APR mensual
        self.assertIn("PMT = -599.55", usar(1, 1, 12, 1, 360, 6, 100000, 0))

    def test_ear(self):
        # 1.01^12 - 1
        self.assertIn("EAR = 12.6825%", usar(3, 1, 12, 12))

    def test_van_y_tir(self):
        t = usar(6, 1, 10, 10, "-100 60 60", 1)
        self.assertIn("NPV = 4.13", t)
        self.assertIn("IRR = 13.0662%", t)

    def test_proyecto(self):
        # OCF = (600-300)*0.7 + 300 = 510 durante 3 años; inversión 900
        self.assertIn("NPV = 368.29", usar(7, 900, 1, 3, 3, 0, 1, 1, 600, 30, 1, 0, 10, ""))

    def test_impuestos_por_tramos(self):
        # 7500 + 6250 + 1700
        self.assertIn("Impuesto = 15450.00", usar(11, 2, 80000))

    def test_bono(self):
        self.assertIn("Precio = 877.11", usar(12, 1, 1000, 8, 1, 10, 10))

    def test_gordon(self):
        # 2.10 / (0.10 - 0.05)
        self.assertIn("P0 = 42.00", usar(13, 1, 1, 1, 2, 5, 10, 0))

    def test_wacc(self):
        # 0.6*10 + 0.4*5*0.7
        self.assertIn("WACC = 7.4000%", usar(14, 2, 2, 60, 40, 0, 10, 5, 30))

    def test_ayuda(self):
        self.assertIn("Atajos", usar(15))


if __name__ == "__main__":
    unittest.main()
