"""Team adaptation of Grant Jenks' Snake, Free Python Games.
https://grantjenks.com/docs/freegames/snake.html
"""
import turtle as t
from random import choice, sample
from freegames import square

COLORS = ("green", "blue", "purple", "orange", "black")
STEPS = {"Left": (-10, 0), "Right": (10, 0), "Up": (0, 10), "Down": (0, -10)}
BOARD = [(x, y) for x in range(-190, 190, 10) for y in range(-190, 190, 10)]


def add(point, step):
    return point[0] + step[0], point[1] + step[1]


class Game:
    def __init__(self):
        self.body = [(10, 0)]
        self.food = (0, 0)
        self.colors = sample(COLORS, 2)
        self.direction = self.pending = None
        self.hit = None

    def turn(self, key):
        step = STEPS[key]
        if len(self.body) == 1 or add(step, self.direction) != (0, 0):
            self.pending = step

    def move_food(self):
        candidate = add(self.food, choice(list(STEPS.values())))
        if candidate in BOARD and candidate not in self.body:
            self.food = candidate

    def tick(self):
        if self.hit or not self.pending or self.food is None:
            return
        self.direction = self.pending
        head = add(self.body[-1], self.direction)
        if head not in BOARD or head in self.body:
            self.hit = head
            return
        self.body.append(head)
        if head == self.food:
            occupied = set(self.body)
            free = [p for p in BOARD if p not in occupied]
            self.food = choice(free) if free else None
        else:
            self.body.pop(0)
            self.move_food()


def main():
    t.setup(440, 440)
    t.hideturtle()
    t.tracer(False)
    game = Game()

    def reset():
        nonlocal game
        game = Game()

    def frame():
        game.tick()
        t.clear()
        for point in game.body:
            square(*point, 9, game.colors[0])
        if game.food is not None:
            square(*game.food, 9, game.colors[1])
        if game.hit:
            square(*game.hit, 9, "red")
        status = "Flechas para empezar" if not game.pending else "R para reiniciar"
        if game.hit:
            status = "Choque | R para reiniciar"
        elif game.food is None:
            status = "Ganaste | R para reiniciar"
        t.title(f"Snake | Puntos: {len(game.body)-1} | {status}")
        t.update()
        t.ontimer(frame, 100)

    for key in STEPS:
        t.onkeypress(lambda k=key: game.turn(k), key)
    for key in ("r", "R"):
        t.onkeypress(reset, key)
    t.listen()
    frame()
    t.done()


if __name__ == "__main__":
    main()
