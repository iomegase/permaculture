"""Tests de l'ajout du sol et du climat à la copie d'essai."""
import unittest
import zipfile

import essai_milieu as m


class Regles(unittest.TestCase):
    def test_accord(self):
        for valeur, attendu in ((6, "optimal"), (5, "supporté"), (9, "hors plage")):
            self.assertEqual(m.accord(valeur, "5.8 à 6.8", 4.2, 8.7), attendu)
        self.assertEqual(m.accord(5, "5.8 à 6.8", None, None), "hors plage")

    def test_libelles(self):
        self.assertEqual(m.libelle_climat("wind_speed_02"), "Vent, février")
        with self.assertRaises(KeyError):
            m.libelle_climat("inconnu_02")

    @unittest.skipUnless(m.SOL.exists(), "SoilGrids absent")
    def test_colonnes_de_sol_connues(self):
        with zipfile.ZipFile(m.SOL) as z:
            colonnes = list(m.table(z, "mailles_commune.csv")[0])[2:]
        self.assertEqual({c.split("_")[0] for c in colonnes}, set(m.SOLS))

    @unittest.skipUnless(m.METEO.exists(), "Météo-France absent")
    def test_normales_des_stations(self):
        n = {l[4]: l for l in m.normales()}
        self.assertAlmostEqual(n["PLUIE"][5], 1147, delta=1)      # station de la commune ; WorldClim donnait 792
        self.assertEqual(n["PLUIE"][0], "15038001")
        self.assertAlmostEqual(n["ETE"][5], 19.0, delta=0.1)
        self.assertAlmostEqual(n["MIN_HIVER"][5], -1.1, delta=0.1)

    def test_serie_trop_courte(self):
        with self.assertRaises(ValueError):
            m.moyennes_mensuelles({("199101", "RR"): 80.0}, "RR")


if __name__ == "__main__":
    unittest.main()
