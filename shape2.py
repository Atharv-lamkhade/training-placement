import math

class Shape:  # Parent class
    def calc_area(self):
        pass

    def calc_peri(self):
        pass


class Circle(Shape):  # Child class

    def __init__(self, r):
        self.r = r

    def calc_area(self):
        return math.pi * self.r * self.r

    def calc_peri(self):
        return 2 * math.pi * self.r


# Object creation
r = 4
c1 = Circle(r)

print("Area of Circle =", c1.calc_area())
print("Perimeter of Circle =", c1.calc_peri())