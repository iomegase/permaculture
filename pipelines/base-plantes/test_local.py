"""Tests de l'ajout des observations communales à la copie d'essai."""
import unittest

import essai_local as x


class Regles(unittest.TestCase):
    def test_precision(self):
        self.assertEqual([x.precision(v) for v in ("", "6.0", "6674.0")], ["inconnue", "point", "commune"])

    @unittest.skipUnless(all(a.exists() for a in x.ARCHIVES.values()), "extrait GBIF absent")
    def test_extrait(self):
        for archive in x.ARCHIVES.values():
            lignes = list(x.lire(archive))
            self.assertEqual(len(lignes), len({l["key"] for l, _ in lignes}))
            self.assertLessEqual({l["license"] for l, _ in lignes}, set(x.LICENCES))


if __name__ == "__main__":
    unittest.main()
