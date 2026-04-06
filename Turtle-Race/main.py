import turtle
from turtle import Turtle, Screen
from random import randint
screen = Screen()
screen.setup(500, 400)
user_bet = screen.textinput(title = "Make your bet", prompt= "Which turtle do you think will win the rae? Pick a color: ")
print(user_bet)
colors = ["red", "orange", "yellow", "green", "blue", "purple"]
turtles = []
def start_pos(turtle, pos):
    turtle.penup()
    turtle.goto(x=-230, y=-100 + 33.3 * pos)

for turtle in range(0, 6):
    tim = Turtle(shape="turtle")
    tim.color(colors[turtle])
    start_pos(tim,turtle)
    turtles.append(tim)

is_race_on = False

if user_bet:
    is_race_on = True

while is_race_on:
    for turtle in turtles:
        speed = randint(0,10)
        turtle.forward(speed)
        if turtle.xcor() > 230:
            is_race_on = False
            if turtle.pencolor() == user_bet:
                print(f"You win! {turtle.pencolor()} won the race.")
            else:
                print(f"You lost the bet. {turtle.pencolor()} won the race.")

screen.exitonclick()

