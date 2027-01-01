#Create a Rectangle class with an area() method.

class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width


r1 = Rectangle(10, 5)
r2 = Rectangle(6, 4)

print("Area of Rectangle 1:", r1.area())
print("Area of Rectangle 2:", r2.area())