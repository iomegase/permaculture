"""Tests de l'ajout de Pladias à la copie d'essai."""
import sqlite3
import unittest

import conseil
import essai_pladias as e
import plantes as p


class Regles(unittest.TestCase):
    def test_noms(self):
        self.assertEqual(e.nom_utilisable("Viola tricolor agg."), ("Viola tricolor", True))
        self.assertEqual(e.nom_utilisable("Mentha spicata s. l."), ("Mentha spicata", True))
        self.assertEqual(e.nom_utilisable("Aa bbb subsp. ccc"), ("Aa bbb subsp. ccc", False))
        for nom in ("Crataegus", "Cucurbita pepo Pepo Group", "Salix matsudana ‘Tortuosa’", "Rumex acetosa × R. arifolius", "Orchis ×loreziana nothosubsp. kisslingii"):
            self.assertIsNone(e.nom_utilisable(nom)[0], nom)

    def test_periode(self):
        self.assertEqual(e.periode("5.0", "5.0"), "mai")
        self.assertEqual(e.periode("6.0", "8.0"), "juin à août")

    def test_mots(self):
        self.assertEqual(e.traduire("thrips"), "thrips")
        with self.assertRaises(KeyError):
            e.traduire("mot jamais vu")

    @unittest.skipUnless(e.DOSSIER.exists(), "données Pladias absentes")
    def test_tous_les_tableaux_sont_compris(self):
        d = e.lire()
        self.assertEqual(set(d), set(e.TRAITS))
        self.assertEqual(d["PLA_EXTENSION"]["Acorus calamus"][1], 13)  # 0,13 m, comme GRooT

    def test_listes_rouges(self):
        self.assertEqual(e.rouge("C1t"), "C1t : en danger critique, en déclin")
        self.assertEqual(e.rouge("taxon is not on the Red List"), "hors liste")
        self.assertIsNone(e.uicn("LC(NA)"))
        with self.assertRaises(KeyError):
            e.uicn("XX")

    def test_perturbations(self):
        self.assertIn("une fois tous les 100 ans", e.perturbations("-2.0")[0])
        self.assertIn("1 fois par an", e.perturbations("0.0")[0])
        self.assertIn("3.3 fois par an", e.perturbations("0.523")[0])

    def test_hors_calcul(self):
        source = (p.ICI / "conseil.py").read_text(encoding="utf-8")
        self.assertNotIn("PLA_", source)
        self.assertFalse({t for _, ts in conseil.SECTIONS for t in ts} & set(e.TRAITS))


class Bases(unittest.TestCase):
    def compter(self, base):
        with sqlite3.connect(f"{base.as_uri()}?mode=ro", uri=True) as db:
            return db.execute("SELECT count(*) FROM measurement WHERE trait_id LIKE 'PLA\\_%' ESCAPE '\\'").fetchone()[0]

    @unittest.skipUnless(p.BASE.exists(), "base absente")
    def test_base_principale_sans_pladias(self):
        self.assertEqual(self.compter(p.BASE), 0)


if __name__ == "__main__":
    unittest.main()
