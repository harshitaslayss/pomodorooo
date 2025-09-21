import random
import turtle
from turtle import Turtle, Screen
tim= Turtle()
tim.shape("circle")
tim.color("pink3")
turtle.colormode(255)

#square 100 x 100

def draw_square():
    tim.color("darkblue")
    for _ in range(0,4):
        tim.forward(100)
        tim.right(90)


def draw_dashed_line():
    for _ in range(0,15):
        tim.forward(10)
        tim.penup()
        tim.forward(10)
        tim.pendown()

def draw_shape(sides):
    angle= (360/sides)
    for _ in range(0,sides):
        tim.forward(100)
        tim.right(angle)

colors= ["red","darkblue","lightblue","magenta","black","brown","orange2","yellow3","pink2","purple","gray","green2"]
angles= [90,180,360,270]

def draw_loop():
    for shape_n in range(3,11):
        tim.color(random.choice(colors))
        draw_shape(shape_n)

def draw_random():
    tim.pensize(15)
    tim.speed("fastest")
    for _ in range(200):
        tim.color(set_random_colour())
        tim.forward(30)
        tim.setheading(random.choice(angles))

def set_random_colour():
    r= random.randint(0,255)
    g= random.randint(0, 255)
    b= random.randint(0, 255)

    new_color= (r,g,b)
    return new_color

def draw_circle():
    tim.color(set_random_colour())
    tim.circle(80)

def draw_spirogram(count):
    tim.speed("fastest")
    for _ in range(count):
        draw_circle()
        tim.left(360/count)


draw_spirogram(100)






screen= Screen()
screen.exitonclick()