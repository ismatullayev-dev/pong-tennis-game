"""Two-player paddle tennis with keyboard controls."""
from dataclasses import dataclass

@dataclass
class Ball:
    x: float = 0
    y: float = 0
    dx: float = 5
    dy: float = 3

    def step(self, left, right):
        self.x += self.dx
        self.y += self.dy
        if abs(self.y) >= 205:
            self.y = max(-205, min(205, self.y))
            self.dy *= -1
        if self.dx < 0 and -325 <= self.x <= -305 and abs(self.y-left) <= 55:
            self.dx = abs(self.dx)
        if self.dx > 0 and 305 <= self.x <= 325 and abs(self.y-right) <= 55:
            self.dx = -abs(self.dx)
        if abs(self.x) > 350:
            point = 0 if self.x > 0 else 1
            self.x = self.y = 0
            self.dx = -5 if point == 0 else 5
            return point
        return None

def main():
    import turtle
    screen = turtle.Screen()
    screen.setup(720, 460)
    screen.bgcolor("#101c30")
    screen.title("Neon Tennis")
    screen.tracer(0)
    def paddle(x, color):
        p = turtle.Turtle("square")
        p.color(color)
        p.shapesize(5, 0.7)
        p.penup()
        p.goto(x, 0)
        return p
    left, right = paddle(-325, "cyan"), paddle(325, "orange")
    ball = Ball()
    sprite = turtle.Turtle("circle")
    sprite.color("white")
    sprite.penup()
    marker = turtle.Turtle(visible=False)
    marker.color("white")
    marker.penup()
    marker.goto(0, 174)
    scores = [0, 0]
    def move(p, d):
        p.sety(max(-155, min(155, p.ycor()+d)))
    for key, p, d in [("w", left, 22), ("s", left, -22), ("Up", right, 22), ("Down", right, -22)]:
        screen.onkeypress(lambda p=p,d=d: move(p,d), key)
    screen.listen()
    def tick():
        point = ball.step(left.ycor(), right.ycor())
        if point is not None:
            scores[point] += 1
        sprite.goto(ball.x, ball.y)
        marker.clear()
        marker.write(f"{scores[0]}  :  {scores[1]}", align="center", font=("Arial", 22, "bold"))
        screen.update()
        if max(scores) < 7:
            screen.ontimer(tick, 16)
        else:
            marker.goto(0, 0)
            marker.write(f"Player {scores.index(7)+1} wins!", align="center", font=("Arial", 24, "bold"))
            screen.update()
    tick()
    screen.mainloop()

if __name__ == "__main__":
    main()
