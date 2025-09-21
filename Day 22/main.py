from paddle import Paddle
import turtle
from turtle import Screen
from ball import Ball
import time
from scoreboard import Scoreboard
SLEEPTIME= 0.1

screen = Screen()
screen.bgcolor("black")
screen.screensize(canvwidth=800, canvheight=600)
screen.title("Pong")
screen.tracer(0)

l_paddle= Paddle((-350,0))
r_paddle= Paddle((350,0))
ball= Ball()
score= Scoreboard()

turtle.listen()
turtle.onkey(fun=l_paddle.move_up, key="w")
turtle.onkey(fun=l_paddle.move_down, key="s")
turtle.onkey(fun=r_paddle.move_up, key="Up")
turtle.onkey(fun=r_paddle.move_down, key="Down")




game_is_on= True
while game_is_on:
    screen.update()
    time.sleep(ball.move_speed)
    ball.move()

    if ball.ycor() > 280 or ball.ycor()< -280:
        ball.bounce_y()

    if ball.distance(r_paddle)<50 and ball.xcor() >320 or ball.distance(l_paddle)<50 and ball.xcor()<-320:
        ball.bounce_x()


    if ball.xcor()>380:
        ball.reset_position()
        score.l_score_increase()

    if ball.xcor() < -380:
        ball.reset_position()
        score.r_score_increase()



screen.exitonclick()