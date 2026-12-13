"""Tests de l'ajout de LEDA, DoPI et GRIN à la copie d'essai."""
import sqlite3
import unittest

import essai_sources as s
import plantes as p


class Regles(unittest.TestCase):
    def test_noms_leda(self):
        self.assertEqual(s.nom_leda("Allium scorodoprasum s. rotundum"), ("Allium scorodoprasum subsp. rotundum", False))
        self.assertEqual(s.nom_leda("Rosa canina ag."), ("Rosa canina", True))
        self.assertEqual(s.nom_leda("Rubus fruticosus ag. L."), ("Rubus fruticosus", True))
        self.assertIsNone(s.nom_leda("Taraxacum Sec. Erythrosperma")[0])
        self.assertIsNone(s.nom_leda("delete species")[0])

    def test_noms_grin(self):
        self.assertEqual(s.nom_grin("Glycine max (L.) Merr. ")[0], "Glycine max")
        self.assertEqual(s.nom_grin("Aa bbb Hook. f. subsp. ccc Benth.")[0], "Aa bbb subsp. ccc")
        self.assertEqual(s.nom_grin("Aa bbb Hook. f. ex Benth.")[0], "Aa bbb")
        self.assertIsNone(s.nom_grin("Vicia faba L. unranked major (Harz) Beck")[0])

    def test_preuve_dopi(self):
        self.assertEqual(s.niveau({"3", "1", "4"}), 1)
        self.assertEqual(s.niveau({"4"}), 4)
        self.assertIsNone(s.niveau({"NA", "243"}))

    def test_resume(self):
        self.assertEqual(s.resumer([2.0], "m"), ("2 m, 1 relevé", 2.0, 2.0))
        self.assertEqual(s.resumer([1.0, 3.0], "m", [0.5]), ("2 m (de 0.5 à 3), 2 relevés", 0.5, 3.0))

    @unittest.skipUnless((s.BRUT / "leda").exists(), "LEDA absent")
    def test_leda_entierement_compris(self):
        self.assertEqual(set(s.leda()), set(s.LEDA))

    def test_hors_calcul(self):
        code = (p.ICI / "conseil.py").read_text(encoding="utf-8")
        for mot in ("LED_", "GRI_", "visite_fleur"):
            self.assertNotIn(mot, code)

    @unittest.skipUnless(p.BASE.exists(), "base absente")
    def test_base_principale_intacte(self):
        with sqlite3.connect(f"{p.BASE.as_uri()}?mode=ro", uri=True) as db:
            self.assertEqual(db.execute("SELECT count(*) FROM source WHERE id IN ('PLADIAS','LEDA','DOPI','GRIN')").fetchone()[0], 0)


if __name__ == "__main__":
    unittest.main()
