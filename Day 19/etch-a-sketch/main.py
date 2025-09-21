from turtle import Turtle, Screen

tim= Turtle()
screen= Screen()

def move_forward():
    tim.forward(100)

def move_backward():
    tim.back(100)

def turn_anticlockwise():
    tim.left(10)

def turn_clockwise():
    tim.right(10)

def clear_screen():
    tim.clear()
    tim.penup()
    tim.home()
    tim.pendown()

screen.listen()
screen.onkey(key= "w", fun=move_forward)
screen.onkey(key= "s", fun=move_backward)
screen.onkey(key= "a", fun=turn_anticlockwise)
screen.onkey(key= "d", fun=turn_clockwise)
screen.onkey(key= "c", fun=clear_screen)

screen.exitonclick()
