"""Tests des règles de rattachement et, si la base existe, de son contenu."""
import json
import sqlite3
import unittest

import conseil
import ecarts
import extraire_globi
import plantes as p
import sources


def index(acceptes=(), synonymes=()):
    i = p.Index()
    for nom, taxon, validite in acceptes:
        i.ajouter(i.acceptes, nom, taxon, validite)
        i.noms[taxon] = nom
    for nom, taxon, validite in synonymes:
        i.ajouter(i.synonymes, nom, taxon, validite)
    return i


class Rattachement(unittest.TestCase):
    def test_nom_accepte_prioritaire(self):
        i = index([("Aa bb", "1", "Valid"), ("Cc dd", "2", "Valid")], [("Aa bb", "2", "")])
        self.assertEqual(i.chercher("Aa bb")[0], "1")

    def test_homonyme_illegitime_ecarte(self):
        i = index([("Aa cc", "1", "Valid"), ("Aa dd", "2", "Valid")], [("Aa bb", "1", ""), ("Aa bb", "2", "Illegitimate")])
        self.assertEqual(i.chercher("Aa bb")[0], "1")

    def test_homonymes_non_departages(self):
        i = index([("Aa cc", "1", "Valid"), ("Aa dd", "2", "Valid")], [("Aa bb", "1", ""), ("Aa bb", "2", "")])
        self.assertIsNone(i.chercher("Aa bb")[0])

    def test_synonymie_sans_parente_a_relire(self):
        i = index([("Aspilia silphioides", "1", "Valid")], [("Achillea setacea", "1", "Valid")])
        self.assertEqual(i.chercher("Achillea setacea")[::2], (None, "Aspilia silphioides"))

    def test_kew_confirme_une_synonymie_douteuse(self):
        i = index([("Lathyrus oleraceus", "1", "Valid")], [("Pisum sativum", "1", "")])
        self.assertIsNone(i.chercher("Pisum sativum")[0])
        i.kew["Pisum sativum"] = ("Lathyrus oleraceus", "Lam.")
        self.assertEqual(i.chercher("Pisum sativum")[0], "1")

    def test_kew_departage_par_auteur(self):
        i = index([("Aa bb", "1", "Valid"), ("Aa bb", "2", "Valid")])
        i.auteurs = {"1": "L.", "2": "(Hook.) Gray"}
        i.kew["Aa bb"] = ("Aa bb", "(Hook.) Gray")
        self.assertEqual(i.chercher("Aa bb")[0], "2")

    def test_nom_non_verifie_seul(self):
        i = index()
        i.non_verifies["Taraxacum officinale"] = {"9"}
        self.assertEqual(i.chercher("Taraxacum officinale")[0], "9")

    def test_parente_malgre_accord(self):
        self.assertTrue(p.parente_visible("Cyanus triumfettii", "Centaurea triumfettii"))
        self.assertTrue(p.parente_visible("Aster albus", "Galatella alba"))

    def test_agregat(self):
        self.assertEqual(p.nettoyer_nom("Achillea millefolium aggr."), ("Achillea millefolium", True))
        self.assertEqual(p.nettoyer_nom("Abies alba"), ("Abies alba", False))

    def test_formes_de_noms(self):
        self.assertEqual(sources.formes("Citrus xsinensis (L.) Osbeck")[0], "Citrus × sinensis")
        self.assertEqual(sources.formes("Vigna unguiculata L. Walp.")[0], "Vigna unguiculata")
        self.assertEqual(sources.formes("Acer negundo subsp. negundo")[0], "Acer negundo subsp. negundo")
        self.assertEqual(sources.formes("Musa sp."), [])

    def test_noms_d_organismes(self):
        self.assertTrue(sources.nom_valable("Aglais io"))
        self.assertTrue(sources.nom_valable("Tomato yellow leaf curl virus"))
        for n in ("no name", "NA", "KP894277", "BOLD:AAA3070", "D. catawba", ""):
            self.assertFalse(sources.nom_valable(n), n)

    def test_longueurs(self):
        self.assertEqual(sources.longueur("60-90cm"), (0.6, 0.9))
        self.assertEqual(sources.longueur("3 feet"), (0.914, 0.914))
        self.assertIsNone(sources.longueur("Ground cover"))

    def test_signe_selon_intervalle_de_confiance(self):
        self.assertEqual([sources.signe(*x) for x in ((-1, .2), (1, .2), (.1, .2), (1, None))], [-1, 1, 0, None])

    def test_verdict(self):
        self.assertEqual(conseil.classer("culture_associee", "LER", [1.3, 1.2], [None, None]), 1)
        self.assertEqual(conseil.classer("allelopathie", "ln", [-1, -1, .1], [-1, -1, 0]), -1)
        self.assertEqual(conseil.classer("concurrence", "coefficient", [-200], [None]), 0)

    def test_ecart_intervalles(self):
        self.assertEqual(p.ecart((8.5, 8.5), (4, 9)), 0)
        self.assertEqual(p.ecart((8.5, 8.5), (2, 4)), 4.5)


class EcoCrop(unittest.TestCase):
    def test_choix_avec_virgule_entre_parentheses(self):
        self.assertEqual(sources.eco_choix("poorly (saturated >50% of year), well (dry spells)"), ["gorgé d'eau", "bien drainé"])

    def test_moyen_selon_la_colonne(self):
        self.assertEqual(sources.eco_choix("heavy, medium"), ["lourd", "moyen"])
        self.assertEqual(sources.eco_choix("medium (4-10 dS/m)"), ["moyenne"])

    def test_valeur_absente(self):
        self.assertEqual((sources.eco_choix("NA"), sources.eco_choix("")), ([], []))


@unittest.skipUnless(p.BASE.exists(), "base non construite")
class Bien(unittest.TestCase):
    def ligne(self, **v):
        return {"caractere": "whole plant height", "auteur": "", "methode": "", "adresse": ""} | v

    def test_jeux_retenus(self):
        self.assertTrue(sources.bien_retenu(self.ligne(auteur="Greg Reams")))
        self.assertTrue(sources.bien_retenu(self.ligne(methode="Maximum height")))

    def test_semis_et_arbres_records_ecartes(self):
        self.assertFalse(sources.bien_retenu(self.ligne(auteur="Newbery DM", methode="Seedlings were measured")))
        self.assertFalse(sources.bien_retenu(self.ligne(methode="Maximum height", adresse="http://x/bigtrees/register.php")))
        self.assertFalse(sources.bien_retenu(self.ligne()))

    def test_hauteurs_douteuses(self):
        self.assertTrue(sources.hauteur_douteuse([12.4, 0.3], []))
        self.assertTrue(sources.hauteur_douteuse([60], [0.1, 1, 5]))
        self.assertFalse(sources.hauteur_douteuse([60], [0.1, 1]))
        self.assertFalse(sources.hauteur_douteuse([20, 25], [10, 15, 30]))


class Globi(unittest.TestCase):
    def test_vecteurs_et_visiteurs(self):
        self.assertFalse(extraire_globi.acteur_plausible("vecteur", ""))
        self.assertFalse(extraire_globi.acteur_plausible("visite", "Fungi"))
        self.assertTrue(extraire_globi.acteur_plausible("visite", ""))
        self.assertTrue(extraire_globi.acteur_plausible("mycorhize", "Fungi"))

    def test_relations_vagues_jamais_importees(self):
        self.assertFalse(extraire_globi.VAGUES & set(extraire_globi.RELATIONS))

    def test_categories_informatives_hors_calcul(self):
        for c in ("visite", "vecteur", "mycorhize", "allelopathie", "tue"):
            self.assertIn(f"'{c}'", conseil.INFORMATIVES)
            self.assertNotIn(f"'{c}'", conseil.NUISIBLES)


class Contenu(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(f"{p.BASE.as_uri()}?mode=ro", uri=True)
        self.addCleanup(self.db.close)

    def un(self, q, *a):
        return self.db.execute(q, a).fetchone()[0]

    def test_resume_identique_a_la_feuille_de_synthese(self):
        """Compare la base à une feuille du classeur que la construction n'utilise pas."""
        feuille = p.lire_feuilles(p.ELL, {"Tab-IVs-Tichy-et-al2023"})["Tab-IVs-Tichy-et-al2023"][2:]
        mesures = {i: v for i, v in self.db.execute("SELECT id, raw_value FROM measurement WHERE source_id='ELL'")}
        compares = 0
        for l in feuille:
            for facteur, col in zip(p.FACTEURS, "CDEFGH"):
                cle = f"ELL-{facteur[0]}-{l['A']}"
                if cle in mesures:
                    a, b = p.nombre(mesures[cle]), p.nombre(l[col])
                    self.assertEqual(a is None, b is None, cle)
                    if a is not None:
                        # La synthèse est arrondie à une décimale et ramène à 0 les valeurs négatives.
                        self.assertLessEqual(abs(max(a, 0) - b), 0.0501, cle)
                    compares += 1
        self.assertEqual(compares, len(mesures))

    def test_bornes_contiennent_la_valeur(self):
        self.assertEqual(self.un("SELECT count(*) FROM measurement WHERE source_id='ELL' AND raw_value<>'x' AND "
                                 "(CAST(raw_value AS REAL)<value_low-0.0501 OR CAST(raw_value AS REAL)>value_high+0.0501)"), 0)

    def test_milieu_jamais_sur_un_synonyme(self):
        self.assertEqual(self.un("SELECT count(*) FROM ecologie JOIN taxon_info USING(taxon_id) WHERE status NOT IN ('accepted','unresolved')"), 0)

    def test_habitats_complets(self):
        """Chaque valeur du classeur est dans la base, sauf celles des noms signalés."""
        colonnes = {"Constant": "frequence", "Diagnostic": "fidelite", "Dominant": "dominance"}
        signales = {l[0] for l in self.db.execute("SELECT name FROM nom_non_rattache WHERE source_id='FLV'")}
        base = {}
        for code, nom, *valeurs in self.db.execute("SELECT habitat_code, source_name, frequence, fidelite, dominance FROM habitat_espece"):
            base.update({(code, nom, c): v for c, v in zip(("frequence", "fidelite", "dominance"), valeurs) if v is not None})
        for l in p.lire_feuilles(p.FLV, {"Data"})["Data"][1:]:
            nom = " ".join(l["D"].split())
            if nom not in signales:
                self.assertAlmostEqual(base.pop((l["A"].strip(), nom, colonnes[l["C"]])), float(l["E"]), delta=0.0501)
        self.assertEqual(base, {})

    def test_effet_allelopathique_conforme_a_la_source(self):
        """Solidago canadensis sur la laitue : premier essai de la source, -4,7 %."""
        a, c = (self.un("SELECT taxon_id FROM taxon_info WHERE name=? AND status='accepted'", n) for n in ("Solidago canadensis", "Lactuca sativa"))
        self.assertGreater(self.un("SELECT count(*) FROM effet WHERE acteur_id=? AND cible_id=? AND valeur=-0.0479 AND source_id='ALLELO'", a, c), 0)

    def test_arachide_mal_nommee_absente(self):
        self.assertEqual(self.un("SELECT count(*) FROM effet JOIN taxon_info ON taxon_id IN (acteur_id,cible_id) WHERE name='Apios americana' AND source_id='ASSOC'"), 0)

    def test_pistes_sans_envahissante_ni_arbre_pour_la_tomate(self):
        db = p.ouvrir()
        self.addCleanup(db.close)
        t = p.trouver(db, "tomate")
        pistes, _ = conseil.calculer_pistes(db, t, False, conseil.ravageurs_communs(db, t), set())
        noms = {db.execute("SELECT name FROM taxon_info WHERE taxon_id=?", (x[1],)).fetchone()[0] for x in pistes}
        self.assertIn("Borago officinalis", noms)
        self.assertFalse(noms & {"Reynoutria sachalinensis", "Reynoutria japonica", "Sequoiadendron giganteum", "Elymus repens", "Ailanthus altissima"})

    def test_ecocrop_complet_pour_le_noyer(self):
        v = dict(self.db.execute("SELECT trait_id, raw_value FROM measurement JOIN taxon_info USING(taxon_id) WHERE name='Juglans regia' AND source_id='ECOCROP'"))
        self.assertEqual((v["GEL"], v["GEL_REPOS"], v["DRAINAGE"], v["ALTITUDE_MAX"]), ("-2", "-24", "bien drainé", "3650"))

    def test_compagnes_permapeople_presentes(self):
        self.assertGreater(self.un("SELECT count(*) FROM compagnonnage"), 500)

    def test_bien_complete_sans_remplacer(self):
        self.assertGreater(self.un("SELECT count(*) FROM measurement WHERE source_id='BIEN'"), 2500)
        self.assertEqual(0, self.un("SELECT count(*) FROM measurement b JOIN measurement a USING(taxon_id, trait_id) "
                                    "WHERE b.source_id='BIEN' AND a.source_id<>'BIEN'"))

    def test_donnees_ecartees_gardees_en_json(self):
        resume = json.loads((ecarts.DOSSIER / "_resume.json").read_text(encoding="utf-8"))["sources"]
        for source, r in resume.items():
            with self.subTest(source):
                d = json.loads((ecarts.DOSSIER / f"{source}.json").read_text(encoding="utf-8"))
                self.assertEqual(r["nombre"], len(d["donnees"]))
                self.assertTrue(all(x["raison"] and (x["donnee"] or x.get("nom")) for x in d["donnees"]))

    def test_chaque_nom_refuse_est_dans_le_json(self):
        textes = {}
        manquants = []
        for source, nom in self.db.execute("SELECT source_id, name FROM nom_non_rattache"):
            if source not in textes:
                textes[source] = (ecarts.DOSSIER / f"{source}.json").read_text(encoding="utf-8")
            if nom and json.dumps(nom, ensure_ascii=False)[1:-1] not in textes[source]:
                manquants.append((source, nom))
        self.assertEqual([], manquants)

    def test_desmodium_signale_contre_striga(self):
        self.assertTrue(self.un("SELECT count(*) FROM relation_vivante r JOIN taxon_info i USING(taxon_id) "
                                "WHERE categorie='allelopathie' AND name='Striga hermonthica' AND organisme='Desmodium uncinatum'"))

    def test_pas_de_faux_rattachement_aspilia(self):
        self.assertEqual(self.un("SELECT count(*) FROM ecologie JOIN taxon_info USING(taxon_id) WHERE genus='Aspilia'"), 0)


if __name__ == "__main__":
    unittest.main()
