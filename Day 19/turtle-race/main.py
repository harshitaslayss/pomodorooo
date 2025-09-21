import random
from turtle import Turtle, Screen

colors= ["blue","pink","yellow","red","gray","green"]
positions= [-80,-50,-20,10,40,70]
all_turtles =[]
screen= Screen()
user_turtle= screen.textinput("TURTLE RACE","Choose your turtle")
race_start= True


for count in range(0,6):
    new_turtle= Turtle(shape="turtle")
    new_turtle.color(colors[count])
    new_turtle.penup()
    new_turtle.sety(positions[count])
    new_turtle.setx(-300)
    all_turtles.append(new_turtle)

while race_start:
    for member_turtle in all_turtles:
        if member_turtle.xcor()> 230:
            race_start= False
            race_winner= member_turtle.pencolor()
            if race_winner== user_turtle:
                print(f"You have won! yayay {race_winner} was indeed the winner.")
            else:
                print(f"Oh no, you've lost. The winner was {race_winner}")
        random_speed= random.randint(0,10)
        member_turtle.forward(random_speed)



screen.screensize(400,500)
screen.exitonclick()