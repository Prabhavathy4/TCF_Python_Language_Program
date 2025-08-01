import math

class Shape:
    def __init__(self, name):
        self.name = name

    def calculate_area(self):
        raise NotImplementedError("Subclasses must implement this method")

class Rectangle(Shape):
    def __init__(self, length, breadth):
        super().__init__("Rectangle")
        self.length = length
        self.breadth = breadth

    def calculate_area(self):
        return self.length * self.breadth

class Circle(Shape):
    def __init__(self, radius):
        super().__init__("Circle")
        self.radius = radius

    def calculate_area(self):
        return math.pi * self.radius ** 2

class Triangle(Shape):
    def __init__(self, base, height):
        super().__init__("Triangle")
        self.base = base
        self.height = height

    def calculate_area(self):
        return 0.5 * self.base * self.height

# --- MAIN ---
shapes = []

choice = int(input("How many shapes do you want to enter? "))
for _ in range(choice):
    print("\nChoose Shape: 1.Rectangle  2.Circle  3.Triangle")
    s_type = int(input("Enter your choice: "))

    if s_type == 1:
        l = float(input("Enter length: "))
        b = float(input("Enter breadth: "))
        shapes.append(Rectangle(l, b))
    elif s_type == 2:
        r = float(input("Enter radius: "))
        shapes.append(Circle(r))
    elif s_type == 3:
        base = float(input("Enter base: "))
        height = float(input("Enter height: "))
        shapes.append(Triangle(base, height))
    else:
        print("Invalid choice!")

print("\nAreas of Shapes:")
for s in shapes:
    print(f"{s.name}: {s.calculate_area():.2f}")
