"""Tests de « dominer ». Lecture seule."""
import unittest

import conseil
import dominer as d
import essai_pladias as e
import plantes as p


class Dominer(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.avant, p.BASE = p.BASE, e.COPIE
        cls.db = p.ouvrir()
        cls.id = lambda s, n: p.trouver(cls.db, n)

    @classmethod
    def tearDownClass(cls):
        cls.db.close()
        p.BASE = cls.avant

    def test_fougere(self):
        r, _ = d.pistes(self.db, self.id("Pteridium aquilinum"))
        arbres = [l["plante"] for l in r["arbres"]]
        self.assertIn(self.id("Fagus sylvatica"), arbres[:5])          # le seul arbre confirmé par une étude
        for clair in ("Pinus sylvestris", "Betula pendula", "Larix decidua"):  # leur ombre ne suffit pas, même étude
            self.assertNotIn(self.id(clair), arbres)

    def test_jamais_envahissante(self):
        for nom in ("Pteridium aquilinum", "Elymus repens"):
            for ls in d.pistes(self.db, self.id(nom))[0].values():
                for l in ls:
                    self.assertFalse(conseil.envahissante(self.db, l["plante"]))
                    self.assertNotEqual(l["plante"], self.id("Calystegia sepium"))

    def test_freins_seulement(self):
        for g in d.freins(self.db, self.id("Hypochaeris glabra")):
            for _, qs, _ in g:
                self.assertTrue(all(q["verdict"] == -1 and q["direction"] == "reçu" for q in qs))

    def test_sans_donnees(self):
        h = d.page(self.db, self.id("Abelmoschus ficulneus"))
        self.assertIn("Aucun essai dans la base", h)
        self.assertNotIn("None", h)


if __name__ == "__main__":
    unittest.main()
