import turtle
import pandas as pd
from turtle import Turtle,Screen

screen= Screen()
image= "blank_states_img.gif"
screen.title("US States Game")
screen.addshape(image)

turtle.shape(image)
data= pd.read_csv("50_states.csv")
all_states= data.state.to_list()
correct_states=[]

while len(correct_states)< 50:
    answer_state= screen.textinput(title="Guess the state", prompt=f"{len(correct_states)}/50 states correct.").title()
    state_data = data[data.state == answer_state]
    if answer_state== "Exit":
        missing_states= [state for state in all_states if state not in correct_states]
        new_data= pd.DataFrame(missing_states)
        new_data.to_csv("missing_states")
        break

    if answer_state in all_states:
        correct_states.append(answer_state)
        x = state_data.x.item()
        y = state_data.y.item()

        t= turtle.Turtle()
        t.hideturtle()
        t.penup()
        t.goto(x,y)
        t.write(answer_state)





