"""La méthode de test retrouve un effet fabriqué et ignore le hasard."""
import random
import unittest

import essai_indices as i


class Methode(unittest.TestCase):
    def setUp(self):
        random.seed(3)
        i.TIRAGES, self.avant = 300, i.TIRAGES
        self.v = {e: random.random() for e in range(25)}
        self.couples = [(a, b) for a in range(25) for b in range(25) if a != b and random.random() < .25]

    def tearDown(self):
        i.TIRAGES = self.avant

    def test_effet_present(self):
        g = [[(a, b, -(self.v[a] - self.v[b]) + random.gauss(0, .2)) for a, b in self.couples]]
        rho, p = i.hasard(i.stat_b, g, self.v, self.v)
        self.assertLess(rho, -.5)
        self.assertLess(p, .02)

    def test_effet_absent(self):
        """Un effet propre à chaque espèce mais sans lien avec le caractère ne doit pas passer trop souvent."""
        faux = 0
        for _ in range(30):
            autre = {e: random.random() for e in self.v}
            g = [[(a, b, autre[a] - autre[b]) for a, b in self.couples]]
            faux += i.hasard(i.stat_b, g, self.v, self.v)[1] < .05
        self.assertLessEqual(faux, 5)

    def test_residus(self):
        x = [random.random() for _ in range(50)]
        self.assertLess(max(map(abs, i.residus(x, x))), 1e-9)

    def test_holm(self):
        self.assertEqual(i.holm({"a": .01, "b": .04}, 10), {"a": .1, "b": .36})


if __name__ == "__main__":
    unittest.main()
