from ball import Ball
from paddle import Paddle
from scoreboard import Scoreboard

class Match:
    def __init__(self):
        self.left, self.right = Paddle(), Paddle()
        self.ball = Ball()
        self.score = Scoreboard()

    def step(self):
        if self.score.champion:
            return
        b = self.ball
        b.step()
        for direction, paddle in ((-1, self.left), (1, self.right)):
            if b.vx * direction > 0 and 330 <= b.x * direction <= 365 and abs(b.y - paddle.y) <= 55:
                b.x = direction * 330
                b.vx = -direction * min(12, abs(b.vx) + 0.4)
                b.vy = max(-8, min(8, (b.y - paddle.y) / 6))
        if abs(b.x) > 400:
            self.score.point("left" if b.x > 0 else "right")
            b.reset(-1 if b.x > 0 else 1)
