"""Tests de l'ajout de Ciqual, FoodData Central et FPI à la copie d'essai."""
import unittest
from unittest import mock

import essai_nutrition as n
import plantes as p


class Regles(unittest.TestCase):
    def test_noms(self):
        self.assertEqual(n.noms_possibles("Daucus carota L. subsp. Sativus"), [("Daucus carota subsp. sativus", "exact"), ("Daucus carota", "espece")])
        self.assertEqual(n.noms_possibles("Citrus limon (L.) Burm. f."), [("Citrus limon", "exact")])
        self.assertEqual(n.noms_possibles("Zea mays L. convar. saccharata"), [("Zea mays", "espece")])
        self.assertEqual(n.noms_possibles("vitis vinifera"), [("Vitis vinifera", "exact")])
        for nom in ("Musa spp.", "Rubus", "Salicornia sp.", "Pisum sativum and Daucus carota", "(Genus and species unknown or multiple)", "NA"):
            self.assertEqual(n.noms_possibles(nom), [], nom)

    def test_etats(self):
        for nom, etat in (("Carotte, crue", "cru"), ("Figs, dried, uncooked", "séché"), ("Potatoes, boiled, cooked in skin, flesh, without salt", "cuit"), ("Oil, olive, salad or cooking", "transformé"),
                          ("Orange juice, raw", "transformé"), ("Petits pois, appertisés, égouttés", "transformé"), ("Nuts, pecans", "non précisé"), ("Garlic, raw", "cru")):
            self.assertEqual(n.etat(nom), etat, nom)

    def test_teneurs(self):
        self.assertEqual([n.teneur(x) for x in ("-", "", "< 0,2", "traces", "0", "4,41")], [None, None, (0.2, "<"), (None, "traces"), (0.0, "="), (4.41, "=")])
        with self.assertRaises(ValueError):
            n.teneur("environ 3")

    def test_amandier(self):
        self.assertEqual(p.NOMS_RELUS["Prunus dulcis"], "Prunus amygdalus")

    @unittest.skipUnless(p.BASE.exists(), "base absente")
    def test_nom_inconnu(self):
        """Un nom introuvable propose des noms proches au lieu de planter."""
        with self.assertRaises(SystemExit):
            p.trouver(p.ouvrir(), "pinar")

    def test_fpi(self):
        self.assertEqual(n.nom_fpi("Uvaria chamae ssp. aaaa")[0], "Uvaria chamae subsp. aaaa")
        self.assertIsNone(n.nom_fpi("Plantago sp")[0])

    @unittest.skipUnless(n.CIQUAL.exists(), "Ciqual absent")
    def test_ciqual_entier(self):
        with mock.patch.object(n.ecarts, "ecarter"):   # rien à écrire sur le disque pendant un test
            nutriments, aliments = n.lire_ciqual()
        self.assertEqual(len(nutriments), len({x[0] for x in nutriments}))
        self.assertEqual({v[3] for v in nutriments if v[3]}, set(n.COMMUNS))
        self.assertGreater(len(aliments), 300)


if __name__ == "__main__":
    unittest.main()
