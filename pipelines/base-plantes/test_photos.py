"""Tests de l'ajout des photos à la copie d'essai."""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import essai_photos as x
import plantes as p


class Regles(unittest.TestCase):
    def test_mois(self):
        self.assertEqual(x.mois_local("2016-07-31T22:00:00.000Z"), 8)
        self.assertEqual(x.mois_local("2016-12-31T23:00:00.000Z"), 1)
        self.assertEqual(x.mois_local("2016-07-17T10:00:00.000Z"), 7)
        self.assertIsNone(x.mois_local(""))

    def test_zone(self):
        self.assertEqual([x.zone(*c) for c in (("45.3", "2.6"), ("33.8", "-87.5"), ("-20", "55"), ("", ""))], list(x.ZONES))

    def test_nom(self):
        self.assertEqual(x.sans_auteur("Hedychium coronarium J.Koenig", "J.Koenig"), "Hedychium coronarium")
        self.assertEqual(x.sans_auteur("Urtica dioica", ""), "Urtica dioica")

    def test_telechargees(self):
        with tempfile.TemporaryDirectory(dir=p.RACINE / "database") as d, mock.patch.object(x, "NOUVELLES", Path(d)):
            (Path(d) / "Urtica_dioica.jpg").write_bytes(b"\xff\xd8abc\xff\xd9")
            self.assertEqual(list(x.telechargees(["Urtica dioica", "Acer campestre"])), ["Urtica dioica"])
            (Path(d) / "Acer_campestre.jpg").write_bytes(b"\xff\xd8abc")
            with self.assertRaises(ValueError):
                x.telechargees(["Acer campestre"])

    def test_hors_calcul(self):
        code = (p.ICI / "conseil.py").read_text(encoding="utf-8")
        self.assertNotIn("calendrier_photo", code)

    @unittest.skipUnless((x.DOSSIER / "Photos-botaniques.zip").exists(), "photos absentes")
    def test_credits_complets(self):
        credits = x.extraire_images()
        self.assertEqual(len(credits), 53)
        self.assertTrue(all(l["auteur"] and l["licence_declaree"] and l["base"] in x.BASES for l in credits))


if __name__ == "__main__":
    unittest.main()
