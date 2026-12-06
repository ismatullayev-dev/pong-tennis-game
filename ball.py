from dataclasses import dataclass

@dataclass
class Ball:
    x: float = 0
    y: float = 0
    vx: float = 5
    vy: float = 3
    def reset(self, direction=1):
        self.x = self.y = 0
        self.vx = 5 * direction
        self.vy = 3
    def step(self):
        self.x += self.vx
        self.y += self.vy
        if abs(self.y) >= 235:
            self.y = max(-235, min(235, self.y))
            self.vy *= -1
