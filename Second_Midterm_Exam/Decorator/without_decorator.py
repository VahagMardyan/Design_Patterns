class Circle:
    def draw(self):
        print("Drawing a circle")

class RedCircle(Circle):
    def draw(self):
        super().draw()
        print("Adding color red")

class BorderedCircle(Circle):
    def draw(self):
        super().draw()
        print("Adding border 5")

class RedBorderedCircle(Circle):
    def draw(self):
        super().draw()
        print("Adding color red")
        print("Adding border 5")

class Square:
    def draw(self):
        print("Drawing a square")

class GreenSquare(Square):
    def draw(self):
        super().draw()
        print("Adding color green")

class BorderedSquare(Square):
    def draw(self):
        super().draw()
        print("Adding border 7")

class GreenBorderedSquare(Square):
    def draw(self):
        super().draw()
        print("Adding color green")
        print("Adding border 7")

gbs = GreenBorderedSquare()
gbs.draw() # Drawing a square; Adding color green; Adding border 7
