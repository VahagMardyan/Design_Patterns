from abc import ABC, abstractmethod
import math


class Renderer(ABC):
    @abstractmethod
    def draw_polygon(self, points: list[tuple[float, float]]) -> None:
        pass

    @abstractmethod
    def draw_ellipse(self, cx: float, cy: float, rx: float, ry: float) -> None:
        pass

class VectorRenderer(Renderer):
    def draw_polygon(self, points):
        pts = " ".join(f"{x},{y}" for x, y in points)
        print(f"[SVG] <polygon points='{pts}'/>")

    def draw_ellipse(self, cx, cy, rx, ry):
        print(f"[SVG] <ellipse cx='{cx}' cy='{cy}' rx='{rx}' ry='{ry}'/>")

class RasterRenderer(Renderer):
    def draw_polygon(self, points):
        print(f"[Pixels] Filling polygon with {len(points)} vertices: {points}")

    def draw_ellipse(self, cx, cy, rx, ry):
        print(f"[Pixels] Filling ellipse at ({cx}, {cy}), radius {rx}x{ry}")

class Shape(ABC):
    def __init__(self, renderer: Renderer):
        self.renderer = renderer

    @abstractmethod
    def draw(self) -> None:
        pass

class Circle(Shape):
    def __init__(self, renderer, x, y, r):
        super().__init__(renderer)

        self.x, self.y, self.radius = x, y, r

    def draw(self):
        self.renderer.draw_ellipse(self.x, self.y, self.radius, self.radius)

class Square(Shape):
    def __init__(self, renderer, x, y, side):
        super().__init__(renderer)

        self.x, self.y, self.side = x, y, side

    def draw(self):
        x, y, s = self.x, self.y, self.side

        self.renderer.draw_polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)])

class Triangle(Shape):
    def __init__(self, renderer, x, y, side):
        super().__init__(renderer)
        self.x, self.y, self.side = x, y, side

    def draw(self):
        h = self.side * math.sqrt(3) / 2
        x, y, s = self.x, self.y, self.side
        self.renderer.draw_polygon([(x, y), (x + s, y), (x + s/2, y - h)])

if __name__ == '__main__':
    for r in (VectorRenderer(), RasterRenderer()):
        for shape in (Circle(r, 10, 10, 5), Square(r, 0, 0, 4), Triangle(r, 0, 10, 6)):
            shape.draw()

