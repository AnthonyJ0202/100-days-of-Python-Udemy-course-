from turtle import Turtle
class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("white")
        self.penup()
        self.dir_x = 10
        self.dir_y = 10
        self.move_speed = 0.1
    def move(self):
        self.goto(self.xcor() + self.dir_x, self.ycor() + self.dir_y)

    def bounce_vertical(self):
        self.dir_y *= -1


    def bounce_horizontal(self):
        self.dir_x = -self.dir_x
        self.move_speed *= 0.9


    def reset_ball(self):
        self.goto(0, 0)
        Ball.bounce_horizontal(self)

