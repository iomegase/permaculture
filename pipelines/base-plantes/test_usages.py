"""Tests de l'ajout des usages traditionnels, du jardinage et des variétés."""
import unittest

import essai_usages as x
import plantes as p


class Regles(unittest.TestCase):
    def test_traduction(self):
        self.assertEqual(x.traduire("Fever"), ("fièvre", "fièvre et infections"))
        self.assertEqual(x.traduire("Ache(Head)"), ("douleur (tête)", "douleurs, muscles et os"))
        self.assertEqual(x.traduire("Poison?")[1], "danger")
        self.assertEqual(x.traduire("Antidote(Poison)")[1], "forme générale")  # un contrepoison n'est pas un poison
        self.assertEqual(x.traduire("Mot jamais vu"), (None, None))

    def test_un_terme_une_famille(self):
        self.assertEqual(len(x.SENS), sum(len(v) for v in x.TERMES.values()))

    def test_noms(self):
        self.assertEqual(x.nom_duke({"TAXON": "Aconitum japonicumvar.eizanense"}), "Aconitum japonicum var. eizanense")
        self.assertEqual(x.nom_duke({"TAXON": "Solanum varium"}), "Solanum varium")

    def test_hors_calcul(self):
        code = (p.ICI / "conseil.py").read_text(encoding="utf-8")
        for mot in ("usage_traditionnel", "danger_duke", "jardinage", "dose_activite"):
            self.assertNotIn(mot, code)


if __name__ == "__main__":
    unittest.main()
