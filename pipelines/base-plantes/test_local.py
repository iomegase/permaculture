"""Tests de l'ajout des observations communales à la copie d'essai."""
import unittest

import essai_local as x


class Regles(unittest.TestCase):
    def test_precision(self):
        self.assertEqual([x.precision(v) for v in ("", "6.0", "6674.0")], ["inconnue", "point", "commune"])

    @unittest.skipUnless(all(a.exists() for a in x.ARCHIVES.values()), "collecte GBIF absente")
    def test_collecte(self):
        for archive in x.ARCHIVES.values():
            lignes = list(x.lire(archive))
            self.assertEqual(len(lignes), len({l["key"] for l, _ in lignes}))
            self.assertEqual(len(lignes), 18122)      # l'ancien extrait, interrompu, n'en avait que 6 156
            self.assertLessEqual({l["license"] for l, _ in lignes}, set(x.LICENCES))


if __name__ == "__main__":
    unittest.main()
