# Snake | Collaborative Python project

Catch moving food with the arrow keys. Each catch adds one point and one segment. Red marks a collision. Press **R** to restart.

## Run on Windows

In PowerShell, open the project folder. Use Python 3.10+ with Tk support.

    python -m pip install freegames==2.5.3
    python -m unittest -v
    python snake.py

## Team credits

The original project notes credit Santiago Román Villalobos Bolaños (@SantR968) with sampling two distinct colors per round from a five-color palette, reserving red for collisions. He merged [pull request 1](https://github.com/SantR968/snake-equipo/pull/1).

Teammate @a01665964-web contributed random food movement and boundary checks through a fork.

Based on [Free Python Games by Grant Jenks](https://grantjenks.com/docs/freegames/snake.html).

## Portfolio revision

This AI-assisted revision restores both documented features, separates game state from Turtle drawing, and adds a restart key. Food skips blocked steps. Nine tests cover game logic without opening a window.

Manual check: press Left first to catch the food at the center. The title should show one point. Press R to return to the starting position with zero points.
