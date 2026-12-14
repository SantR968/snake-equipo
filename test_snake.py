import unittest
from unittest.mock import patch
from snake import Game, COLORS

class SnakeTests(unittest.TestCase):
    def setUp(self):
        self.g = Game()

    def test_palette(self):
        self.assertEqual(len(set(self.g.colors)), 2)
        self.assertNotIn("red", COLORS)

    def test_wait(self):
        self.g.tick()
        self.assertEqual(self.g.body, [(10, 0)])

    def test_growth(self):
        self.g.turn("Left")
        self.g.tick()
        self.assertEqual(len(self.g.body), 2)
        self.assertNotIn(self.g.food, self.g.body)

    def test_food_step(self):
        with patch("snake.choice", return_value=(0, 10)):
            self.g.move_food()
        self.assertEqual(self.g.food, (0, 10))

    def test_blocked(self):
        with patch("snake.choice", return_value=(10, 0)):
            self.g.move_food()
        self.assertEqual(self.g.food, (0, 0))

    def test_edge(self):
        self.g.food = (180, 0)
        with patch("snake.choice", return_value=(10, 0)):
            self.g.move_food()
        self.assertEqual(self.g.food, (180, 0))

    def test_wall(self):
        self.g.body = [(180, 0)]
        self.g.turn("Right")
        self.g.tick()
        self.assertEqual(self.g.hit, (190, 0))

    def test_self_collision(self):
        self.g.body = [(0,10),(0,0),(10,0),(10,10)]
        self.g.direction = (0,10)
        self.g.turn("Left")
        self.g.tick()
        self.assertEqual(self.g.hit, (0,10))

    def test_reverse(self):
        self.g.turn("Left")
        self.g.tick()
        self.g.turn("Right")
        self.assertEqual(self.g.pending, (-10,0))
