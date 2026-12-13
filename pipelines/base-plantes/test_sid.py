"""Tests de l'ajout de SID à la copie d'essai."""
import unittest

import essai_sid as s


class Regles(unittest.TestCase):
    def test_noms(self):
        self.assertEqual(s.nom_sid("Aa bbb subsp. ccc var. ddd")[0], "Aa bbb var. ddd")
        for nom in ("Acacia sp.", "Aa bbb subsp. Cylindrical inflorescences", "Aa bbb cv. Comet"):
            self.assertIsNone(s.nom_sid(nom)[0], nom)

    def test_sol(self):
        self.assertIsNone(s.sol("Long-term storage"))
        self.assertEqual(s.sol("a long-term persistent soil seed bank, (maximum longevity >50 years"), "longue, plus de 5 ans, record de plus de 50 ans")

    def test_agents(self):
        self.assertEqual(s.agents("Combination: wind+water"), ["vent", "eau"])
        self.assertEqual(s.agents("Water?"), ["eau (incertain)"])

    @unittest.skipUnless(s.ARCHIVE.exists(), "SID absent")
    def test_tout_est_compris(self):
        self.assertEqual(set(s.lire()[0]), set(s.TRAITS))


if __name__ == "__main__":
    unittest.main()
