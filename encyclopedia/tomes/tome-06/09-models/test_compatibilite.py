import unittest
from compatibilite import score,crown_gap,phenology_overlap,robust_compare
class Test(unittest.TestCase):
 def test_partial(self):
  a=score({'a':3,'b':1},{'a':.8,'b':None},{'p':True}); self.assertAlmostEqual(a['lower'],.6); self.assertAlmostEqual(a['upper'],.85); self.assertAlmostEqual(a['known_score'],.8); self.assertAlmostEqual(a['coverage'],.75)
 def test_zero(self): self.assertEqual(score({'a':1},{'a':0},{})['known_score'],0)
 def test_missing(self): self.assertEqual(score({'a':1},{'a':None},{})['upper'],1); self.assertIsNone(score({'a':1},{'a':None},{})['known_score'])
 def test_filter(self): self.assertEqual(score({'a':1},{'a':1},{'x':False})['status'],'exclu');self.assertEqual(score({'a':1},{'a':1},{'x':None})['status'],'en_attente')
 def test_validation(self):
  with self.assertRaises(ValueError):score({'a':-1},{'a':1},{})
  with self.assertRaises(ValueError):score({'a':1},{'a':1.2},{})
 def test_geometry(self):self.assertAlmostEqual(crown_gap(0,0,2.25,3.5,0,.65),.6)
 def test_overlap(self):self.assertAlmostEqual(phenology_overlap(range(100,116),range(108,121)),8/21);self.assertEqual(phenology_overlap([1],[2]),0);self.assertIsNone(phenology_overlap(None,[2]))
 def test_comparison(self):self.assertEqual(robust_compare(score({'a':1},{'a':.9},{}),score({'a':1},{'a':.6},{})),'A')
if __name__=='__main__':unittest.main()
