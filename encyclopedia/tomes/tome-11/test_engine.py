import unittest,json,copy,sqlite3
from pathlib import Path
from engine import *
P=Path(__file__).parent
class Tests(unittest.TestCase):
 def setUp(self): self.s=json.loads((P/'scenario.json').read_text())
 def test_interval_inside(self): self.assertEqual(interval_score(6.5,[6,7],1),1)
 def test_interval_outside(self): self.assertAlmostEqual(interval_score(7.2,[6,7],1),.8)
 def test_interval_clamp(self): self.assertEqual(interval_score(9,[6,7],1),0)
 def test_unknown(self): self.assertIsNone(interval_score(None,[6,7],1))
 def test_range_error(self): self.assertRaises(ValueError,interval_score,5,[7,6],1)
 def test_missing_critical(self): self.assertEqual(solve(self.s)['scores']['E']['status'],'indeterminate')
 def test_blocked(self): self.assertEqual(solve(self.s)['scores']['G']['status'],'blocked')
 def test_exact(self):
  r=solve(self.s); self.assertEqual(r['status'],'optimal_demo'); self.assertEqual(r['result']['selected'],['A','C','D']); self.assertEqual(r['result']['totals'],dict(area=19,cost=60,water=9))
 def test_infeasible(self):
  self.s['budgets']['area']=1; self.assertEqual(solve(self.s)['status'],'infeasible_demo')
 def test_repeat(self): self.assertEqual(solve(self.s),solve(self.s))
 def test_no_conflict(self): self.assertFalse({'A','F'}<=set(solve(self.s)['result']['selected']))
 def test_no_unsafe(self): self.assertFalse({'E','G'}&set(solve(self.s)['result']['selected']))
 def test_limit(self): self.s['candidates']*=3; self.assertRaises(ValueError,solve,self.s)
 def test_bad_budget(self): self.s['budgets']['cost']=-1; self.assertRaises(ValueError,solve,self.s)
 def test_duplicate(self): self.s['candidates'].append(self.s['candidates'][0]); self.assertRaises(ValueError,solve,self.s)
 def test_pair_fail(self): self.assertFalse(fits_circle(6.9,5,1.5,20,20,placed=[(3,5,2)],margin=.5))
 def test_pair_pass(self): self.assertTrue(fits_circle(7,5,1.5,20,20,placed=[(3,5,2)],margin=.5))
 def test_boundary(self): self.assertFalse(fits_circle(.5,5,1,20,20))
 def test_obstacle(self): self.assertFalse(fits_circle(5,5,1,20,20,obstacles=[(5,5,1)]))
 def test_yield(self): self.assertAlmostEqual(yield_usable(120,2.5,.9,.8,.15),183.6)
 def test_yield_invalid(self): self.assertRaises(ValueError,yield_usable,120,2.5,.9,.8,1.1)
 def test_pareto(self): self.assertEqual(pareto([(100,-80),(90,-60),(85,-85)]),[0,1])
 def test_schema(self):
  c=sqlite3.connect(':memory:'); c.executescript((P/'schema.sql').read_text()); self.assertEqual(c.execute('PRAGMA foreign_keys').fetchone()[0],1); self.assertEqual(len(c.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()),10); c.close()
 def test_foreign_key(self):
  c=sqlite3.connect(':memory:'); c.executescript((P/'schema.sql').read_text());
  with self.assertRaises(sqlite3.IntegrityError): c.execute("INSERT INTO taxon VALUES('a','species','missing',1)")
  c.close()
 def test_weights_example(self):
  p=dict(traits={'ph':[6,7],'light':[.72,1],'water':None},blocked=False); r=suitability(p,self.s['site'],self.s['weights'],self.s['margins'],['ph','light']); self.assertAlmostEqual(r['score'],.8133333333333); self.assertAlmostEqual(r['coverage'],.75); self.assertAlmostEqual(r['conservative'],.61)
if __name__=='__main__': unittest.main(verbosity=2)
