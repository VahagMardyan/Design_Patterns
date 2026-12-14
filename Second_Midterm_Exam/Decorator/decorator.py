from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def draw(self):
        pass

class Circle(Shape):
    def draw(self):
        print("Drawing a circle")

class Square(Shape):
    def draw(self):
        print("Drawing a square")

class ShapeDecorator(Shape): # Decorator
    def __init__(self, shape: Shape):
        self.shape = shape

    def draw(self):
        self.shape.draw()

class Colored(ShapeDecorator): # Concrete Decorator
    def __init__(self, shape, color: str):
        super().__init__(shape)
        self.color = color

    def draw(self):
        super().draw()
        print(f"Adding color {self.color}")

class Bordered(ShapeDecorator): # Concrete Decorator
    def __init__(self, shape, width: int):
        super().__init__(shape)
        self.width = width

    def draw(self):
        super().draw()
        print(f"Adding border {self.width}")

shape = Bordered(Colored(Square(), 'blue'), 7)
shape.draw()
# Drawing a square
# Adding color blue
# Adding border 7
