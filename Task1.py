import math

class Shape:
    def calculate_area(self):
        pass

class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def calculate_area(self):
        return self.length * self.width

class Square(Shape):
    def __init__(self, side):
        self.side = side
    def calculate_area(self):
        return self.side * self.side

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def calculate_area(self):
        return math.pi * self.radius * self.radius


class Cylinder(Shape):
    def __init__(self, radius, height):
        self.radius = radius
        self.height = height
    def calculate_area(self):
        return 2 * math.pi * self.radius * (self.radius + self.height)

rect = Rectangle(10, 5)
sq = Square(4)
cir = Circle(5)
cyl = Cylinder(3, 7)

print("Rectangle Area:", rect.calculate_area())
print("Square Area:", sq.calculate_area())
print("Circle Area:", cir.calculate_area())
print("Cylinder Surface Area:", cyl.calculate_area())