import turtle
from random import randint
import colorgram
from turtle import Screen, Turtle
rgb_colors = []
colors = colorgram.extract('image.jpg', 30)
print(colors)
for color in colors:
    r = color.rgb.r
    g = color.rgb.g
    b = color.rgb.b
    new_color = (r, g ,b)
    rgb_colors.append(new_color)
print(rgb_colors)
color_list = [(198, 13, 32), (248, 236, 25), (40, 76, 188), (39, 216, 69), (238, 227, 5), (227, 159, 49), (29, 40, 154), (212, 76, 15), (17, 153, 17), (241, 36, 161), (195, 16, 12), (223, 21, 120), (68, 10, 31), (61, 15, 8), (223, 141, 206), (11, 97, 62), (219, 159, 11), (54, 209, 229), (19, 21, 49), (238, 157, 216), (79, 74, 212), (10, 228, 238), (73, 212, 168), (93, 233, 198), (65, 231, 239), (217, 88, 51)]
turtle.colormode(255)
timmy = Turtle()
screen = Screen()
original = [-200, -200]
pos_y = original[1]
pos_x = original[0]
for column in range(10):
    for row in range(10):
        timmy.teleport(pos_x, pos_y)
        timmy.dot(20, color_list[randint(0, len(color_list) - 1)])
        pos_x += 50
    pos_x = original[0]
    pos_y += 50
    timmy.teleport(pos_x, pos_y)

print(screen.window_width())
print(screen.window_height())
screen.exitonclick()


