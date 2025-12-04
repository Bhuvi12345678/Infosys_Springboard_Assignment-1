class Shape:
    def area(self):
        return "Area method not implemented"

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius

class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side * self.side


shapes = [Circle(5), Square(4)]

for shape in shapes:
    print("Area:", shape.area())
