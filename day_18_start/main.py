import turtle as t
from turtle import Turtle, Screen
from random import randint
timmy = Turtle()
timmy.color("darkgreen")
timmy.shape("turtle")
colors = ["cyan", "black", "deep pink", "medium slate blue", "gold", "pale green", "midnight blue", "saddle brown", "bisque"]
t.colormode(255)
'''Challenge 2'''
# for i in range(4):
#     timmy.forward(100)
#     timmy.right(90)


'''challenge 3'''
# sides = 3
# angle = 180
# for i in range(10):
#     timmy.pencolor()
#     for j in range(sides):
#         timmy.forward(100)
#         timmy.right(180 - angle/sides)
#     sides += 1
#     angle += 180

'''Challenge 4'''

def random_color():
    r = randint(0, 255)
    g = randint(0, 255)
    b = randint(0, 255)
    rgb = (r, g, b)
    return rgb
#

# for i in range(100):
#     timmy.speed("fastest")
#     timmy.pensize(10)
#     random = randint(0, len(colors) - 1)
#     #timmy.color(colors[random])
#     timmy.pencolor((random_color()))
#     walk = randint(0,3)
#     if walk == 0:
#         timmy.right(90)
#     elif walk == 1:
#         timmy.left(90)
#     elif walk == 2:
#         timmy.right(180)
#     else:
#         timmy.right(0)
#     timmy.forward(20)

'''Challenge 5'''

# def draw_spirograph(gap):
#     for _ in range(int(360 / gap)):
#         timmy.pencolor((random_color()))
#         timmy.speed("fastest")
#         timmy.circle(100)
#         timmy.setheading(timmy.heading() + gap)
# #draw_spirograph(2)
# angle = 5
# for _ in range (int(360 / angle)):
#     timmy.pencolor((random_color()))
#     timmy.speed("fastest")
#     timmy.circle(100)
#     timmy.left(angle)
#     print(timmy.heading())
#
screen = Screen()
screen.exitonclick()
