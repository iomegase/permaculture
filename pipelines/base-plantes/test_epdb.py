"""Tests de l'ajout d'Edible Plant Database."""
import unittest

import essai_epdb as x
import plantes as p

PAGE = """<main><h1 a="b">Achillea millefolium</h1><div><img src="../../images/a.jpeg" alt="x">
 <div class="caption">iNaturalist · <span>cc-by-nc</span><br>(c) philmb</div></div>
<div><h2>Known Hazards</h2><p>{danger}</p></div><div><h2>What to Eat</h2><p>Leaves</p></div>
<div><h2>Dangerous Lookalikes</h2><img src="../../images/lookalikes/cigue.jpg"><p>Conium</p></div>
<div><details><summary>References (2)</summary><li>Livre</li></details></div><h2>More from Asteraceae</h2><a><img src="../../images/voisine.jpg" alt="y"><div class="info">Voisine</div></a></main>"""


class Regles(unittest.TestCase):
    def test_page(self):
        nom, textes, photos = x.lire_page(PAGE.format(danger="May cause rash."))
        self.assertEqual(nom, "Achillea millefolium")
        self.assertEqual(textes, {"dangers": "May cause rash.", "parties mangées": "Leaves", "plantes dangereuses ressemblantes": "Conium", "références": "Livre"})
        self.assertEqual(photos, [("images/a.jpeg", "iNaturalist", "cc-by-nc", "(c) philmb")])  # ni la ciguë, ni la voisine

    def test_aucun_danger_connu_n_est_pas_un_danger(self):
        self.assertNotIn("dangers", x.lire_page(PAGE.format(danger="None known"))[1])
        self.assertIn("dangers", x.lire_page(PAGE.format(danger="None known, but the seeds are toxic."))[1])

    def test_rubrique_inconnue(self):
        with self.assertRaises(ValueError):
            x.lire_page("<h1>A b</h1><h2>Jamais vu</h2><p>x</p>")

    def test_acacia(self):
        faux = x.ACACIA + " The flowers are yellow."
        self.assertEqual(x.juger_description(faux, "Asteraceae", "Achillea"), (False, None))
        self.assertEqual(x.juger_description(faux, "Fabaceae", "Abrus")[0], False)
        self.assertTrue(all(x.juger_description(faux, "Fabaceae", "Vachellia")))
        self.assertTrue(all(x.juger_description(faux, None, None)))      # famille inconnue : pas sûr, donc gardée
        self.assertEqual(x.juger_description("A tree.", "Rosaceae", "Malus"), (True, None))

    def test_noms(self):
        self.assertEqual(x.nom_propre("Abies concolor - (Gordon.&Glend.)Lindl."), "Abies concolor")
        self.assertEqual(x.nom_propre("Abutilon x hybridum - hort."), "Abutilon × hybridum")

    def test_prefixe_zz(self):
        self.assertEqual(x.nom_propre("ZZ Markhamia lutea"), "Markhamia lutea")
        self.assertEqual(x.nom_propre("ZZZ Atropa belladonna"), "Atropa bella-donna")

    def test_hors_calcul(self):
        self.assertNotIn("epdb", (p.ICI / "conseil.py").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
