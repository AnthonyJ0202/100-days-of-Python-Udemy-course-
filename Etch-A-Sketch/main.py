from turtle import Screen, Turtle
tim = Turtle()
screen = Screen()

def move_forwards():
    tim.forward(10)
    
screen.listen()
screen.onkey()