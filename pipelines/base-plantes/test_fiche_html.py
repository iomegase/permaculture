"""Tests des fiches illustrées. Lecture seule."""
import json
import re
import unittest

import conseil
import essai_effets
import essai_pladias as e
import fiche_html as x
import fiche_mots
import plantes as p


class Fiches(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.avant = p.BASE, conseil.NUISIBLES
        p.BASE, conseil.NUISIBLES = e.COPIE, essai_effets.NUISIBLES_ESSAI
        cls.db = p.ouvrir()

    @classmethod
    def tearDownClass(cls):
        cls.db.close()
        p.BASE, conseil.NUISIBLES = cls.avant

    def page(self, nom):
        pl = x.Plante(self.db, p.trouver(self.db, nom))
        return re.sub(r"data:image/[^\"]+", "IMAGE", x.page(pl))

    def test_fichiers_francais(self):
        for f in x.TEXTES.glob("*.json"):
            self.assertLessEqual(set(json.loads(f.read_text(encoding="utf-8"))), x.CLES)

    def test_achillee(self):
        h = self.page("Achillea millefolium")
        self.assertEqual(h.count('src="IMAGE"'), 6)  # cinq photos, et la première en tête
        self.assertLess(h.index('id="precautions"'), h.index("À manger"))
        self.assertEqual([h.count(f'id="c{n}"') for n in range(1, 14)], [1] * 13)
        self.assertNotIn("pas encore traduit", h)
        self.assertNotIn("None", h)

    def test_aucune_donnee_oubliee(self):
        self.assertEqual(set(fiche_mots.PLACE), {l[0] for l in self.db.execute("SELECT id FROM trait_definition")})
        pl = x.Plante(self.db, p.trouver(self.db, "Achillea millefolium"))
        h = x.page(pl)
        for trait, ls in pl.mesures.items():
            if ls:
                self.assertIn(x.x(x.LIBELLES.get(trait, pl.unites[trait][0])) + "<small>", h, trait)

    def test_photos_jamais_montrees_sans_relecture(self):
        self.assertNotIn("<img", self.page("Solanum lycopersicum"))

    def test_mortelle_ou_aliment(self):
        for nom in ("Digitalis purpurea", "Conium maculatum", "Aconitum napellus"):
            self.assertIn("Ne pas consommer", self.page(nom), nom)
        self.assertNotIn("Ne pas consommer", self.page("Solanum tuberosum"))

    def test_plante_peu_connue(self):
        h = self.page("Abelmoschus ficulneus")
        self.assertNotIn("None", h)

    def test_valeur_centrale(self):
        pl = x.Plante(self.db, p.trouver(self.db, "Achillea millefolium"))
        self.assertAlmostEqual(pl.milieu("SID_MASSE"), 0.13)      # pas le milieu de l'étendue, 0,57
        self.assertEqual(x.nombre(7692.3), "7 690")
        self.assertEqual(x.nombre(-1.81), "−1,81")

    def test_thuyone_et_extension(self):
        h = self.page("Achillea millefolium")
        self.assertIn("À surveiller : thuyone", h)      # sans teneur dans la base, elle était invisible
        self.assertIn("14 cm par an</text>", h)
        self.assertNotIn("À surveiller : thuyone", self.page("Daucus carota"))

    def test_poison_epdb(self):
        notees = self.db.execute("SELECT DISTINCT taxon_id, nom_source FROM fiche_epdb WHERE nom_source LIKE 'ZZZ %'").fetchall()
        self.assertEqual(len(notees), 11)
        for taxon, n in notees:
            self.assertIn("<b>Ne pas consommer.</b>", x.page(x.Plante(self.db, taxon)), n)
        self.assertNotIn("Ne pas consommer", self.page("Daucus carota"))

    def test_rien_de_cache(self):
        h = self.page("Achillea millefolium")
        t = p.trouver(self.db, "Achillea millefolium")
        for sql in ("SELECT DISTINCT organisme FROM relation_vivante WHERE taxon_id=?", "SELECT DISTINCT c.nom FROM plante_compose JOIN compose c ON c.id=compose_id WHERE taxon_id=?",
                    "SELECT DISTINCT activite FROM plante_compose JOIN activite_compose USING(compose_id) WHERE taxon_id=?", "SELECT x.texte FROM texte_epdb x JOIN fiche_epdb f ON f.id=x.fiche_id WHERE f.taxon_id=?"):
            absents = [l[0] for l in self.db.execute(sql, (t,)) if x.x(l[0]) not in h]
            self.assertEqual(absents[:5], [], f"{len(absents)} absents : {sql}")

    def test_termes_scientifiques(self):
        self.assertEqual(x.savant("PLA_FORME_VIE", "vivace ou bisannuelle, bourgeons au ras du sol"), "hémicryptophyte (bourgeons au ras du sol)")
        self.assertEqual(x.savant("LED_FORME_VIE", "bourgeons au ras du sol (2), annuelle (1)"), "hémicryptophyte (bourgeons au ras du sol) (2), thérophyte (annuelle) (1)")
        self.assertEqual(x.medical("Febrifuge", "fait baisser la fièvre"), "fébrifuge (fait baisser la fièvre)")
        self.assertEqual(x.medical("Diuretic", None), "diurétique")

    def test_sous_especes_nommees(self):
        h = self.page("Carlina acaulis")
        self.assertIn("Juillet à septembre (subsp. acaulis) ; juin à septembre (subsp. caulescens)", h)
        self.assertIn("Atractylis gummifera", h)      # sosie mortel
        self.assertNotIn("pas encore traduit", h)

    def test_plante_a_spores(self):
        h = self.page("Pteridium aquilinum")
        self.assertIn("Pas de fleurs", h)
        self.assertIn("300 000 000 spores par plante", h)
        for faux in ("<b>Floraison</b>", "sur ses fleurs", "graines par plante", "pas encore traduit", "None"):
            self.assertNotIn(faux, h)

    def test_rien_ne_manque_en_silence(self):
        """Textes étrangers visibles, sans clic ; catégorie vide : son nom et « No content »."""
        h = self.page("Epimedium sagittatum")
        besoins = re.search(r'<dl class="besoins">.*?</dl>', h, re.S)[0]
        self.assertIn("Mi-ombre", besoins)
        self.assertIn("<dt>Acidité du sol</dt><dd><p>No content", besoins)
        for n in (6, 9):
            self.assertRegex(h, rf'id="c{n}"><h2>.*?</h2><p class="vide">No content</p></section>')
        h = self.page("Abelmoschus ficulneus")
        self.assertIn("(en anglais)", h)
        for nom in ("Abelmoschus ficulneus", "Schoenoxiphium ecklonii"):
            h = self.page(nom)
            self.assertNotIn('<ul class="liste"></ul>', h)
            for n in range(1, 14):
                self.assertNotRegex(h, rf'id="c{n}">(?:<div[^>]*>)*<h2>[^\n]*?</h2></section>')

    def test_climat_mesure(self):
        h = self.page("Carlina acaulis")
        h = h[h.index('id="c13"'):]
        self.assertRegex(h, r"1.147 mm par an")
        self.assertIn("Saignes", h)
        for faux in ("792 mm", "16,4 °C", "−1,81 °C"):      # maille WorldClim de 13 x 18 km
            self.assertNotIn(faux, h)

    def test_credits(self):
        self.assertEqual(x.credit("(c) philmb, some rights reserved (CC BY-NC)", "cc-by-nc", "iNaturalist"), "philmb, iNaturalist, CC BY-NC")
        self.assertEqual(x.credit("Dave", "http://creativecommons.org/publicdomain/zero/1.0/", "GBIF"), "Dave, GBIF, CC0")


if __name__ == "__main__":
    unittest.main()
