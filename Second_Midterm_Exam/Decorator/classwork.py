from abc import ABC, abstractmethod

# Component
class Shape(ABC):
    @abstractmethod
    def draw(self):
        pass

# Concrete components
class Circle(Shape):
    def draw(self):
        print("Drawing a circle")

class Square(Shape):
    def draw(self):
        print("Drawing a square")

# Decorator
class ShapeDecorator(Shape):
    def __init__(self, shape: Shape):
        self._shape = shape

    def draw(self):
        self._shape.draw()

# Concrete decorators
class Colored(ShapeDecorator):
    def __init__(self, shape: Shape, color: str):
        super().__init__(shape)
        self.color = color

    def draw(self):
        super().draw()
        print(f"Adding color {self.color}")

class Bordered(ShapeDecorator):
    def __init__(self, shape: Shape, width: int):
        super().__init__(shape)
        self.width = width

    def draw(self):
        super().draw()
        print(f"Adding border of width {self.width}")

circle = Circle()
circle.draw()

colored_circle = Colored(Circle(), 'red')
colored_circle.draw()

shape = Bordered(Colored(Square(), 'blue'), 5)
shape.draw()

