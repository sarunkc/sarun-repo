import math
class Shape:
    def get_perimeter(self):
        raise NotImplementedError

    def get_area(self):
        raise NotImplementedError


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def get_perimeter(self):
        return 2 * (self.width + self.height)

    def get_area(self):
        return self.width * self.height

    def is_square(self):
        return self.width == self.height

    def get_width(self):
        return self.width

    def get_length(self):
        return self.height

class Triangle(Shape):
    def __init__(self, s1, s2, s3):
        self.s1 = s1
        self.s2 = s2
        self.s3 = s3

    def get_perimeter(self):
        return self.s1 + self.s2 + self.s3

    def get_area(self):
        # Heron's formula
        s = self.get_perimeter() / 2
        area = math.sqrt(s * (s - self.s1) * (s - self.s2) * (s - self.s3))
        return area

def main():
    rect = Rectangle(5, 7)
    print(f"Rectangle perimeter: {rect.get_perimeter()}")
    print(f"Rectangle area: {rect.get_area()}")
    print(f"Is rectangle a square: {rect.is_square()}")
    print(f"Rectangle width: {rect.get_width()}")
    print(f"Rectangle length: {rect.get_length()}")

    tri = Triangle(4, 5, 6)
    print(f"Triangle perimeter: {tri.get_perimeter()}")
    print(f"Triangle area: {tri.get_area():.2f}")

if __name__ == "__main__":
    main()