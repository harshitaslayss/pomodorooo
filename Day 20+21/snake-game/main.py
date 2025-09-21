import time
from snake import Snake
from turtle import Screen
from food import Food
from scoreboard import Score



screen= Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("My Snake Game")
screen.tracer(0)

snake = Snake()
food= Food()
score= Score()

game_is_on= True
screen.listen()
screen.onkey(snake.move_right, "Right")
screen.onkey(snake.move_left, "Left")
screen.onkey(snake.move_up, "Up")
screen.onkey(snake.move_down, "Down")


while game_is_on:
    screen.update()
    time.sleep(0.1)
    snake.move()


#detect snake collision
    if snake.head.distance(food)<15:
        food.refresh()
        snake.extend()
        score.score_update()

    for segment in snake.segments:
        if segment== snake.head:
            pass
        elif snake.head.distance(segment)< 10:
            score.reset()
            snake.reset()
    if snake.head.xcor()> 280 or snake.head.ycor()> 280 or snake.head.xcor()< -280 or snake.head.ycor()< -280:
        score.reset()
        snake.reset()



screen.exitonclick()