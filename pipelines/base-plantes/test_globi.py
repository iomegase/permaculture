"""Tests de l'ajout du GloBI de décembre à la copie d'essai."""
import sqlite3
import unittest

import essai_globi as x

INSECTE = ("Animalia", "Insecta", "Hemiptera", "Aphididae")
ABEILLE = ("Animalia", "Insecta", "Hymenoptera", "Apidae")


def base():
    db = sqlite3.connect(":memory:")
    db.execute("PRAGMA foreign_keys=ON")
    db.executescript("""
        CREATE TABLE source(id TEXT PRIMARY KEY, title, url, license, version, retrieved_at);
        CREATE TABLE nom_non_rattache(source_id REFERENCES source(id), nom, raison, propose);
        CREATE TABLE relation_vivante(taxon_id, categorie, organisme, groupe, ordre, famille, observations INTEGER, etudes INTEGER, source_id, effet, preuve, preuves, PRIMARY KEY(taxon_id,categorie,organisme,source_id)) WITHOUT ROWID;
        CREATE TABLE auxiliaire(proie, organisme, categorie, ordre, famille, observations INTEGER, source_id, PRIMARY KEY(proie,organisme,categorie)) WITHOUT ROWID;
        INSERT INTO relation_vivante VALUES
            ('T1','consommation','Aphis fabae','insecte','Hemiptera','Aphididae',3,1,'GLOBI','nuisible','compilation','compilation'),
            ('T1','consommation','Bombus ruderatus','insecte','Hymenoptera','Apidae',1,1,'GLOBI','nuisible','compilation','compilation'),
            ('T1','maladie','Uromyces fabae','champignon',NULL,NULL,1,1,'GLOBI','inconnu','ADN','ADN'),
            ('T1','fleur','Apis mellifera','insecte','Hymenoptera','Apidae',9,2,'EUPOLL','inconnu','observation','observation');
        INSERT INTO auxiliaire VALUES('Aphis fabae','Coccinella septempunctata','consommation','Coleoptera','Coccinellidae',4,'GLOBI');""")
    return db


DECEMBRE = {
    ("T1", "consommation", "Aphis fabae"): [{"observation"}, {"eats"}, 5, 2, INSECTE],
    ("T1", "fleur", "Bombus ruderatus"): [{"observation"}, {"visitsFlowersOf"}, 2, 1, ABEILLE],
    ("T1", "maladie", "Uromyces fabae"): [{"compilation"}, {"pathogenOf"}, 1, 1, ("Fungi", "", "", "")],
    ("T1", "consommation", "Sitona lineatus"): [{"compilation"}, {"eats"}, 7, 1, ("Animalia", "Insecta", "Coleoptera", "Curculionidae")],
}


def ennemi(proie, acteur, obs=1):
    return {"hote": proie, "acteur": acteur, "categorie": "consommation", "ordre": "", "famille": "", "observations": str(obs)}


class Decembre(unittest.TestCase):
    def setUp(self):
        self.db = base()
        self.avant = list(self.db.iterdump())
        x.declarer(self.db)
        self.db.execute("INSERT INTO nom_non_rattache VALUES(?,'Planta ignota','absent',NULL)", (x.SOURCE,))
        x.completer(self.db, DECEMBRE)
        x.completer_auxiliaires(self.db, [ennemi("Sitona lineatus", "Carabus auratus")], [ennemi("Aphis fabae", "Coccinella septempunctata", 6), ennemi("Aphis fabae", "Adalia bipunctata")])

    def ligne(self, organisme, categorie):
        return self.db.execute("SELECT source_id, observations, observations_decembre, effet, preuves FROM relation_vivante WHERE organisme=? AND categorie=?", (organisme, categorie)).fetchall()

    def test_relation_commune_jamais_doublee(self):
        self.assertEqual(self.ligne("Aphis fabae", "consommation"), [("GLOBI", 3, 5, "nuisible", "observation, compilation")])

    def test_relation_disparue_gardee_et_effet_revu(self):
        self.assertEqual(self.ligne("Bombus ruderatus", "consommation"), [("GLOBI", 1, None, "inconnu", "compilation")])

    def test_preuve_nouvelle_change_effet(self):
        self.assertEqual(self.ligne("Uromyces fabae", "maladie"), [("GLOBI", 1, 1, "nuisible", "compilation, ADN")])

    def test_relation_nouvelle(self):
        self.assertEqual(self.ligne("Sitona lineatus", "consommation"), [("GLOBI-DEC", 7, 7, "nuisible", "compilation")])

    def test_auxiliaires(self):
        self.assertEqual(self.db.execute("SELECT organisme, observations, source_id, observations_decembre FROM auxiliaire ORDER BY 1").fetchall(),
                         [("Adalia bipunctata", 1, "GLOBI-DEC", 1), ("Carabus auratus", 1, "GLOBI", None), ("Coccinella septempunctata", 4, "GLOBI", 6)])

    def test_retour_a_septembre(self):
        x.retirer(self.db)
        x.retirer(self.db)
        self.assertEqual([l for l in self.db.iterdump() if l.startswith("INSERT")], [l for l in self.avant if l.startswith("INSERT")])

    def test_symbiose(self):
        self.assertEqual(x.effet_commun("symbiose", "bénéfique", {"symbiontOf"}, "", ["compilation"], False), "bénéfique")
        self.assertEqual(x.effet_commun("symbiose", "inconnu", {"commensalistOf"}, "", ["compilation"], False), "inconnu")


if __name__ == "__main__":
    unittest.main()
