from config import WIDTH, HEIGHT, PADDLE_X
from game import Match

def main():
    import turtle
    screen = turtle.Screen()
    screen.setup(WIDTH, HEIGHT)
    screen.bgcolor("#101827")
    screen.title("Paddle Tennis 2.0")
    screen.tracer(0)
    match = Match()

    def sprite(shape, color):
        item = turtle.Turtle(shape)
        item.color(color)
        item.penup()
        return item

    left, right = sprite("square", "cyan"), sprite("square", "orange")
    for p in (left, right):
        p.shapesize(5, 1)
    ball = sprite("circle", "white")
    pen = sprite("square", "white")
    pen.hideturtle()
    pen.goto(0, 205)
    for key, paddle, amount in (("w", match.left, 25), ("s", match.left, -25), ("Up", match.right, 25), ("Down", match.right, -25)):
        screen.onkeypress(lambda p=paddle, a=amount: p.move(a), key)
    screen.listen()

    def tick():
        match.step()
        left.goto(-PADDLE_X, match.left.y)
        right.goto(PADDLE_X, match.right.y)
        ball.goto(match.ball.x, match.ball.y)
        pen.clear()
        score = match.score
        pen.write(f"{score.left} : {score.right}" if not score.champion else f"{score.champion} wins!", align="center", font=("Arial", 22, "bold"))
        screen.update()
        if not score.champion:
            screen.ontimer(tick, 16)
    tick()
    screen.mainloop()

if __name__ == "__main__":
    main()
