import random
import turtle

import colorgram
from turtle import Turtle, Screen
# new_colors= []
# colors= colorgram.extract('img.png',50)
#
# for color in colors:
#     r= color.rgb.r
#     g= color.rgb.g
#     b= color.rgb.b
#     new_color= (r,g,b)
#     new_colors.append(new_color)

rgb_list= [(248, 228, 25), (214, 13, 9), (197, 69, 23), (36, 91, 187), (229, 149, 55), (231, 227, 6), (198, 14, 37), (43, 212, 74), (35, 31, 149), (66, 10, 51), (18, 25, 55), (81, 195, 222), (240, 48, 148), (14, 208, 223), (224, 21, 112), (66, 20, 11), (233, 161, 9), (18, 155, 17), (217, 229, 237), (98, 75, 9), (239, 71, 31), (222, 137, 191), (84, 238, 163), (247, 11, 8), (10, 97, 63), (89, 208, 139), (6, 34, 33), (234, 161, 202), (110, 222, 229), (93, 101, 189), (237, 168, 162), (182, 182, 217), (247, 9, 11), (53, 67, 69), (7, 244, 226)]
tim= Turtle()
turtle.colormode(255)

def draw_grid():
    tim.speed("fastest")
    tim.penup()
    tim.setx(-75)
    tim.sety(-200)
    tim.pendown()
    for _ in range(10):
        for _ in range(10):
            tim.dot(20, random.choice(rgb_list))
            tim.penup()
            tim.forward(50)
            tim.pendown()

        curr_Y = tim.ycor()
        tim.penup()
        tim.setx(-75)
        tim.sety(curr_Y+50)

draw_grid()


screen= Screen()
screen.exitonclick()

