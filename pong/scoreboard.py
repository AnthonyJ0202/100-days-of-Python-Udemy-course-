from turtle import Turtle
class Score(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.penup()
        self.hideturtle()
        self.l_score = 0
        self.r_score = 0
        self.goto(0, 200)
        self.write(f"{self.l_score}    {self.r_score}", align="center", font=("Courier", 80, "normal"))

    def left_score(self):
        self.l_score += 1
        self.clear()
        self.write(f"{self.l_score}    {self.r_score}", align="center", font=("Courier", 80, "normal"))

    def right_score(self):
        self.r_score += 1
        self.clear()
        self.write(f"{self.l_score}    {self.r_score}", align="center", font=("Courier", 80, "normal"))
