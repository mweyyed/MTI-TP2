class Shape:
    def area(self):
        raise NotImplementedError()


class Rectangle(Shape):
    def __init__(self, w, h):
        self.w = w
        self.h = h

    def area(self):
        return self.w * self.h


class Circle(Shape):
    def __init__(self, r):
        self.r = r

    def area(self):
        return 3.14 * self.r * self.r


class Triangle(Shape):
    def __init__(self, b, h):
        self.b = b
        self.h = h

    def area(self):
        return 0.5 * self.b * self.h


# Polymorphism test
shapes = [
    Rectangle(4, 5),
    Circle(3),
    Triangle(10, 2)
]

for s in shapes:
    print("Area =", s.area())
