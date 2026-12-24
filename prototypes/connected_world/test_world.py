import random, unittest
from fractions import Fraction as F
from world_model import World, reachable, open_point
from challenge_generator import LOCATIONS, GRADES, new_problem, check_answer

class WorldTests(unittest.TestCase):
    def test_geometry(self):
        w=World()
        for loc,data in w.maps.items():
            seen=reachable(data)
            if loc=="neighborhood":
                for p in data["portals"]:
                    self.assertIn(tuple(p["approach"]),seen,p["target"])
                    self.assertIn(tuple(p["return"]),seen,p["target"])
                for pt in [(810,100),(952,285),(865,475),(140,120),(390,75)]:
                    self.assertFalse(open_point(data,*pt))
            else:
                self.assertIn(tuple(data["exit"]["approach"]),seen,loc)
                for s in data["stations"]:
                    self.assertIn(tuple(s["approach"]),seen,(loc,s["id"]))
    def test_all_portals_roundtrip(self):
        w=World()
        for portal in w.maps["neighborhood"]["portals"]:
            w.position=tuple(portal["approach"])
            self.assertEqual(w.nearby_portal()["target"],portal["target"])
            self.assertTrue(w.enter(portal["target"]))
            self.assertEqual(w.position,tuple(w.data["player"]["spawn"]))
            w.position=tuple(w.data["exit"]["approach"])
            self.assertTrue(w.exit()); self.assertEqual(w.position,tuple(portal["return"]))
    def test_walk_and_safe_entry(self):
        w=World(); self.assertFalse(w.enter("grocery"))
        for _ in range(100): w.move(-4,0)
        self.assertTrue(open_point(w.data,*w.position))
        self.assertTrue(w.enter("grocery",accessible=True))
    def test_stable_problem_and_progress(self):
        w=World(seed=5);w.enter("kitchen",accessible=True)
        p=w.practice();self.assertIs(w.practice(),p)
        self.assertFalse(w.submit("not a number"));self.assertIs(w.practice(),p)
        self.assertTrue(w.submit(str(p.answer)));self.assertEqual(w.friendship["kitchen"],1)
        self.assertTrue(w.submit(str(p.answer)));self.assertEqual(w.friendship["kitchen"],1)
        w.exit(accessible=True);w.enter("kitchen",accessible=True)
        self.assertEqual(w.practice(),p);self.assertNotEqual(w.practice(fresh=True).fingerprint,p.fingerprint)
        w.grade=5;self.assertEqual(w.practice().grade,5)
    def test_random_generator(self):
        r=random.Random(617)
        for l in LOCATIONS:
            for g in GRADES:
                p=None
                for i in range(101):
                    prior=p;p=new_problem(l,g,r,previous=prior)
                    self.assertEqual((p.location,p.grade),(l,g))
                    self.assertGreaterEqual(p.answer,0)
                    self.assertTrue(check_answer(p,str(p.answer)))
                    self.assertFalse(check_answer(p,str(p.answer+1)))
                    self.assertFalse(check_answer(p,"1/0"))
                    if prior:self.assertNotEqual(prior.fingerprint,p.fingerprint)
    def test_reference_math(self):
        for g in GRADES:
            for l in LOCATIONS:
                p=new_problem(l,g,random.Random(17));v=dict(p.params)
                if p.skill=="pythagorean_diagonal":
                    self.assertEqual(p.answer**2,v["a"]**2+v["b"]**2)
                elif p.skill=="probability":
                    self.assertEqual(p.answer,F(v["blue"],v["silver"]+v["blue"]+v["gold"]))
                elif p.skill=="discount_unit_rate":
                    self.assertEqual(p.answer,F(v["price"]*(100-v["discount"]),v["oz"]*100))
                elif p.skill=="linear_break_even":
                    self.assertEqual(p.answer*(v["k"]+v["d"]),v["fee"]+p.answer*v["k"])
    def test_repeatable_seed(self):
        self.assertEqual(new_problem("corner_store",3,random.Random(22)),new_problem("corner_store",3,random.Random(22)))

if __name__=="__main__": unittest.main()
