import unittest

from neighborhood import Walk
from prototypes.connected_world.world_model import open_point


class WalkTests(unittest.TestCase):
    def setUp(self):
        self.walk = Walk()

    def follow(self, *steps):
        directions = {"U": (0, -6), "D": (0, 6), "R": (6, 0), "L": (-6, 0)}
        for direction, count in steps:
            for _ in range(count):
                self.assertTrue(self.walk.move(*directions[direction]))

    def test_route_to_tami_and_measurement(self):
        w = self.walk
        self.assertFalse(w.enter("kitchen"))
        self.assertFalse(w.enter("grocery", accessible=True))
        self.follow(("U", 24), ("R", 23), ("U", 38), ("R", 16))
        self.assertEqual(w.interaction(), "Enter kitchen")
        self.assertTrue(w.enter("kitchen"))
        self.assertFalse(w.exit())
        self.follow(("U", 9), ("R", 11), ("U", 2))
        self.assertEqual(w.interaction(), "Talk to Tami")
        self.assertEqual(w.resident["artId"], "tami")
        self.follow(("U", 12), ("L", 9))
        self.assertEqual(w.interaction(), "Measure lemon juice")

    def test_island_and_exit(self):
        w = self.walk
        w.enter("kitchen", accessible=True)
        w.move(0, -300)
        self.assertGreater(w.position[1], 135)
        self.assertFalse(w.move(0, -1))
        self.assertTrue(open_point(w.data, *w.position))
        w.exit(accessible=True)
        w.enter("kitchen")
        self.follow(("D", 2))
        self.assertEqual(w.interaction(), "Go outside")
        self.assertTrue(w.exit())
        self.assertEqual(w.position, tuple(w.door["return"]))
        self.assertTrue(open_point(w.data, *w.position))
