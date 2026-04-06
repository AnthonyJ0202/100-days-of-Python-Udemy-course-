from turtle import Turtle
class Paddle(Turtle):
    def __init__(self, position):
        super().__init__()
        self.position = position
        self.color("white")
        self.shape("square")
        self.penup()
        self.setheading(90)
        self.resizemode("user")
        self.turtlesize(stretch_wid=1, stretch_len=5)
        self.goto(position)


    def up(self):
        self.forward(20)
    def down(self):
        self.backward(20)