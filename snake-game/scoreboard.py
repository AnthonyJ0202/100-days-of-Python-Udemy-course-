from turtle import Turtle
with open("high_score.txt", mode="r") as file:
    score = file.read()
class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.high_score = int(score)
        self.color("white")
        self.penup()
        self.goto(0, 260)
        self.write(f"Score: {self.score}. High Score: {self.high_score}", False, align="center", font=("Ariel", 24, "normal"))
        self.hideturtle()

    def update(self):
        self.score += 1
        self.clear()
        self.write(f"Score: {self.score}. High Score: {self.high_score}", False, align="center", font=("Ariel", 24, "normal"))

    def reset(self):
        self.clear()
        if self.score > self.high_score:
            with open("high_score.txt", mode="w") as file:
                file.write(f"{self.score}")
            self.high_score = self.score
        self.score = 0
        self.write(f"Score: {self.score}. High Score: {self.high_score}", False, align="center", font=("Ariel", 24, "normal"))

