class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def is_square(self):
        return self.width == self.height


# Example usage:
Rectangle1 = Rectangle(4, 3)
print("Area:", Rectangle1.area())  # Output: 12
print("Perimeter:", Rectangle1.perimeter())  # Output: 14
print("Is it a square?", Rectangle1.is_square())  # Output: False

Rectangle2 = Rectangle(2, 2)
print("Area:", Rectangle2.area())  # Output: 4
print("Perimeter:", Rectangle2.perimeter())  # Output: 8
print("Is it a square?", Rectangle2.is_square())  # Output: True