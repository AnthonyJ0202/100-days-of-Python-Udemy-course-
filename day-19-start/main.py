from turtle import Screen, Turtle

tim = Turtle()
screen = Screen()


def move_forwards():
    tim.forward(10)

def move_backwards():
    tim.backward(10)

def turn_right():
    tim.rt(10)

def turn_left():
    tim.lt(10)

def clear():
    screen.resetscreen()
screen.listen()
screen.onkey(key="Up", fun= move_forwards)
screen.onkey(key="Down", fun= move_backwards)
screen.onkey(key="Right", fun= turn_right)
screen.onkey(key="Left", fun= turn_left)
screen.onkey(key="c", fun= clear)

screen.exitonclick()