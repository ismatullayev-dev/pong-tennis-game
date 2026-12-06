from dataclasses import dataclass
from config import WIN_SCORE

@dataclass
class Scoreboard:
    left: int = 0
    right: int = 0
    def point(self, player):
        if player == "left":
            self.left += 1
        else:
            self.right += 1
    @property
    def champion(self):
        if self.left >= WIN_SCORE:
            return "Left"
        if self.right >= WIN_SCORE:
            return "Right"
        return None
