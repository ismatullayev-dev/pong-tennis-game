from dataclasses import dataclass
from config import PADDLE_LIMIT

@dataclass
class Paddle:
    y: float = 0
    def move(self, amount):
        self.y = max(-PADDLE_LIMIT, min(PADDLE_LIMIT, self.y + amount))
