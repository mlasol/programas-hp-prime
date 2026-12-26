"""Pruebas de ESE con casos resueltos a mano. Usan solo la biblioteca estándar."""
import contextlib
import io
import os
import sys
import types
import unittest

# Con este módulo presente, ese.py no abre el menú al importarse.
sys.modules["esek_noauto"] = types.ModuleType("esek_noauto")
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "ese"))
import ese  # noqa: E402


def resolver(datos):
    modelo = ese.model(ese.mkD(datos))
    sol = ese.optimize(modelo)
    x = {v["n"]: sol["x"][i] for i, v in enumerate(modelo.v)}
    return sol["ok"], x, ese.mults(modelo, sol)


def un_nudo(demanda, limites):
    return {
        "J": 1, "h": 1, "N": 1, "D0": demanda, "ng": 2,
        "Tc0": [0.02, 20, 0], "Tl0": limites[0],
        "Tc1": [0.01, 25, 0], "Tl1": limites[1],
        "nr": 0, "ns": 0, "nx": 0,
    }


class Despacho(unittest.TestCase):
    def test_sin_limites_activos(self):
        # 20 + 0.04 P1 = 25 + 0.02 P2 y P1 + P2 = 500
        ok, x, m = resolver(un_nudo(500, ([100, 1000], [50, 300])))
        self.assertTrue(ok)
        self.assertAlmostEqual(x["P1"], 250, 4)
        self.assertAlmostEqual(x["P2"], 250, 4)
        self.assertAlmostEqual(m["lam"], 30, 4)

    def test_grupo_en_su_maximo(self):
        # P2 = 200, P1 = 300, lam = 20 + 0.04*300 = 32, mu+ = 32 - 29 = 3
        ok, x, m = resolver(un_nudo(500, ([100, 1000], [50, 200])))
        self.assertTrue(ok)
        self.assertAlmostEqual(x["P1"], 300, 4)
        self.assertAlmostEqual(m["lam"], 32, 4)
        self.assertAlmostEqual(m["mu+_P2"], 3, 4)

    def test_demanda_imposible(self):
        ok, _, _ = resolver(un_nudo(5000, ([100, 1000], [50, 200])))
        self.assertFalse(ok)

    def test_linea_saturada(self):
        # La línea 1-2 solo deja pasar 50 MW: el nudo 2 necesita 50 MW caros.
        ok, x, _ = resolver({
            "J": 1, "h": 1, "N": 2, "sl": 1, "qm": 1, "nl": 1,
            "L0": [1, 2, 1], "F0": [50, -50], "D0": [0, 100], "ng": 2,
            "Tn0": 1, "Tc0": [0, 10, 0], "Tl0": [0, 200],
            "Tn1": 2, "Tc1": [0, 40, 0], "Tl1": [0, 200],
            "nr": 0, "ns": 0, "nx": 0,
        })
        self.assertTrue(ok)
        self.assertAlmostEqual(x["P1"], 50, 4)
        self.assertAlmostEqual(x["P2"], 50, 4)


class Expansion(unittest.TestCase):
    def test_dos_tecnologias(self):
        # Corte en (100000-30000)/(60-20) = 1750 h; la punta dura 730 h.
        datos = {
            "dy": 365, "nb": 2, "b0": [1000, 2], "b1": [500, 22], "nt": 2,
            "t0": [100000, 20, 0, None], "t1": [30000, 60, 0, None],
            "ensl": [None], "ens": None, "co2": 0, "hy": [0, 0],
        }
        ese.SIL[0] = 1
        try:
            (base, punta), coste = ese.ex_resolver(datos)
        finally:
            ese.SIL[0] = 0
        self.assertAlmostEqual(base[0], 500, 2)
        self.assertAlmostEqual(punta[0], 500, 2)
        self.assertAlmostEqual(coste / 174500000, 1, 6)


class Menu(unittest.TestCase):
    def test_ejemplo_del_readme(self):
        entradas = iter(["1", "1", "8", "1", "500", "2", "0.02 20 1500",
                         "100 1000", "0.01 25 1000", "50 300", "0", "0", "0",
                         "3", "0"])
        ese.input = lambda _="": next(entradas)
        salida = io.StringIO()
        try:
            with contextlib.redirect_stdout(salida):
                ese.main()
        finally:
            del ese.input
        self.assertIn("Coste total = 125000 EUR", salida.getvalue())
        self.assertIn("= 30 EUR/MWh", salida.getvalue())


if __name__ == "__main__":
    unittest.main()
