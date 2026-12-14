# Snake — Collaborative Python Project

A collaborative implementation of the classic Snake game
using Python, Turtle and Free Python Games, based on the
original work by Grant Jenks.

## Features

- Dynamic snake movement.
- Randomized color selection.
- Moving food with boundary validation.
- Collision detection.
- Real-time keyboard controls.
- Progressive snake growth.

## Technologies

- Python 3
- Turtle Graphics
- Free Python Games
- Git
- GitHub

## Installation

Clone the repository:

```bash
git clone https://github.com/SantR968/snake-equipo.git
cd snake-equipo
```

Create a virtual environment on Windows:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install freegames
python snake.py
```

## Controls

| Key | Action |
|-----|--------|
| ↑ | Move up |
| ↓ | Move down |
| ← | Move left |
| → | Move right |

## Individual Contributions

### Santiago Román Villalobos Bolaños

- Designed a five-color palette for game elements.
- Implemented randomized color selection using random.sample().
- Ensured distinct colors for the snake and food in each session.
- Reserved red for collision indicators.
- Integrated team contributions through GitHub pull requests.

### Team Member

- Implemented randomized food movement.
- Developed boundary validation for food positioning.
- Introduced dynamic gameplay behavior through the move_food() function.

## Collaborative Development

This project followed a fork-based GitHub workflow.

- Independent development through repository forks.
- Version control with Git.
- Feature integration through pull requests.
- Collaborative source code management.

## Manual Testing

- Verify that snake and food colors are distinct.
- Verify that food remains inside the game boundaries.
- Verify snake growth after collecting food.
- Verify wall and self-collision detection.
- Verify keyboard responsiveness.

## Learning Outcomes

- Event-driven programming.
- Randomization algorithms.
- Coordinate-based movement.
- Conditional logic.
- Collaborative software development.
- Version control.

## Original Source

Based on Free Python Games by Grant Jenks.

[Original Snake Implementation](https://grantjenks.com/docs/freegames/snake.html)

## Project Type

Academic collaborative programming project.
