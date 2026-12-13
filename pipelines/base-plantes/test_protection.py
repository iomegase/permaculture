"""Tests de l'ajout d'EPPO et de TAXREF v18 à la copie d'essai."""
import csv
import io
import unittest
import zipfile

import essai_protection as x


class Regles(unittest.TestCase):
    def test_niveau(self):
        for nom, attendu in (("Anoplophora chinensis (as Malus)", ("Anoplophora chinensis", "genre")), ("Aculops lycopersici (as Solanaceae)", ("Aculops lycopersici", "famille")),
                             ("Cotesia marginiventris (as Noctuidae)", ("Cotesia marginiventris", "famille")), ("Thrips hawaiiensis", ("Thrips hawaiiensis", "espèce")),
                             ("Dyspersa\tapicalis", ("Dyspersa apicalis", "espèce")), ("Aus bus (as Cus dus)", ("Aus bus", "espèce")), ("Aus bus (as Cus sp.)", ("Aus bus", "genre"))):
            self.assertEqual(x.separer(nom), attendu, nom)

    def test_associations_inchangees(self):
        conseil = (x.p.ICI / "conseil.py").read_text(encoding="utf-8")
        for table in ("hote_eppo", "lutte_eppo", "statut_france", "nom_eppo"):
            self.assertNotIn(table, conseil)

    @unittest.skipUnless(x.TAXREF.exists(), "TAXREF v18 absent")
    def test_statuts_connus(self):
        with zipfile.ZipFile(x.TAXREF) as z, z.open("TAXREFv18.txt") as f:
            lecteur = csv.DictReader(io.TextIOWrapper(f, encoding="utf-8-sig", newline=""), delimiter="\t")
            vus = {l[k].strip() for l in lecteur for k in x.TERRITOIRES} - {""}
        self.assertLessEqual(vus, set(x.STATUTS))


if __name__ == "__main__":
    unittest.main()
