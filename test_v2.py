import unittest
from game import Match
from paddle import Paddle

class TestMatch(unittest.TestCase):
    def test_paddle_limits(self):
        p = Paddle()
        p.move(1000)
        self.assertEqual(p.y, 190)
    def test_bounce(self):
        m = Match()
        m.ball.x = 329
        m.step()
        self.assertLess(m.ball.vx, 0)
    def test_point(self):
        m = Match()
        m.ball.x = 399
        m.step()
        self.assertEqual(m.score.left, 1)
        self.assertEqual(m.ball.x, 0)
