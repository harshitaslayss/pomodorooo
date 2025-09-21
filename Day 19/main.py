import turtle
from turtle import Turtle, Screen

tim= Turtle()
sc= Screen()

def move():
    tim.forward(10)

sc.listen()
sc.onkey(key= "space", fun= move)
sc.exitonclick()