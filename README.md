# Paddle Tennis — v2.0

Two-player arcade tennis based on Ismatullayev Kamronbek's original project idea.

## Play
Python 3.10+ and Tkinter desktop required.
Run `python tennis_v2.py`. Left: W/S. Right: Up/Down. First to seven wins.

## Architecture
- `config.py`: court and scoring constants
- `paddle.py`: constrained paddle movement
- `ball.py`: ball motion and wall rebounds
- `game.py`: match state and collision rules
- `scoreboard.py`: scores and winner
- `tennis_v2.py`: Turtle rendering and keyboard events
- `main.py`: original demo retained
- `test_v2.py`: headless tests

Run all tests with `python -m unittest discover -v`.
