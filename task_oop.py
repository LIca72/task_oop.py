import sys
import math


class Shape:
    def perimeter(self):
        raise NotImplementedError

    def area(self):
        raise NotImplementedError


class Square(Shape):
    def __init__(self, side):
        self.side = side

    def perimeter(self):
        return 4 * self.side

    def area(self):
        return self.side ** 2


class Rectangle(Shape):
    def __init__(self, x1, y1, x2, y2):
        self.width = abs(x1 - x2)
        self.height = abs(y1 - y2)

    def perimeter(self):
        return 2 * (self.width + self.height)

    def area(self):
        return self.width * self.height


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def perimeter(self):
        return 2 * math.pi * self.radius

    def area(self):
        return math.pi * self.radius ** 2


def parse_shape(line):
    parts = line.split()
    shape_type = parts[0]

    if shape_type == "Square":
        side = float(parts[-1])
        return Square(side)

    elif shape_type == "Rectangle":
        x1 = float(parts[2])
        y1 = float(parts[3])
        x2 = float(parts[5])
        y2 = float(parts[6])
        return Rectangle(x1, y1, x2, y2)

    elif shape_type == "Circle":
        radius = float(parts[-1])
        return Circle(radius)

    else:
        raise ValueError("Unknown shape")


def format_number(value):
    if value.is_integer():
        return str(int(value))
    return f"{value:.2f}"


def main():
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue

        shape = parse_shape(line)

        perimeter = shape.perimeter()
        area = shape.area()

        shape_name = shape.__class__.__name__

        print(
            f"{shape_name} Perimeter {format_number(perimeter)} "
            f"Area {format_number(area)}"
        )


if __name__ == "__main__":
    main()
    

        

        



        
