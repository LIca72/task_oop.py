# task_oop.py
OOP solution for geometrical shapes task. Reads shapes from stdin and prints perimeter and area.
# Geometrical Shapes Task

This program reads geometrical 2D shapes from standard input and prints their perimeter and area to standard output.

## Supported shapes

- Square
- Rectangle
- Circle

The code is written using OOP, so it is easy to extend with new shapes such as Triangle.

## How to run

```bash
python3 task_oop.py < input.txt

Example input
Square TopRight 1 1 Side 1
Rectangle TopRight 2 2 BottomLeft 1 1
Circle Center 1 1 Radius 2

Example output
Square Perimeter 4 Area 1
Rectangle Perimeter 4 Area 1
Circle Perimeter 12.57 Area 12.57
