import unittest
from main import Ball
class PhysicsTests(unittest.TestCase):
    def test_bounce(self):
        b = Ball(y=204)
        b.step(0,0)
        self.assertLess(b.dy,0)
    def test_score(self):
        b = Ball(x=349)
        self.assertEqual(b.step(0,0),0)
        self.assertEqual(b.x,0)
    def test_paddle(self):
        b = Ball(x=304)
        b.step(0,0)
        self.assertLess(b.dx,0)
