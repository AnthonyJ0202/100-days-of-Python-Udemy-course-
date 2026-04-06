import time
from turtle import Screen
from paddle import Paddle
from ball import Ball
from scoreboard import Score
screen = Screen()
screen.title("Pong")
screen.bgcolor("Black")
screen.setup(800,600)
screen.tracer(0)

r_paddle = Paddle((350,0))
l_paddle = Paddle((-350,0))
ball = Ball()
score = Score()
screen.listen()
screen.onkey(r_paddle.up, "Up")
screen.onkey(r_paddle.down, "Down")
screen.onkey(l_paddle.up, "w")
screen.onkey(l_paddle.down, "s")
game_on = True
while game_on:
    time.sleep(ball.move_speed)
    screen.update()
    ball.move()

    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce_vertical()
    if (ball.xcor() > 320 and ball.distance(r_paddle) < 50) or (ball.xcor() < -320 and ball.distance(l_paddle) < 50):
        ball.bounce_horizontal()

    if ball.xcor() > 380:
        ball.reset_ball()
        score.left_score()
        ball.move_speed = 0.1
    if ball.xcor() < -380:
        ball.reset_ball()
        score.right_score()
        ball.move_speed = 0.1



screen.exitonclick()