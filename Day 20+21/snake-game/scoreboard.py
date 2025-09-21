from turtle import Turtle
FONT= ("Courier", 21, "normal")
ALIGNMENT= "center"


class Score(Turtle):
    def __init__(self):
        super().__init__()
        self.score=0
        with open("data.txt") as data:
           self.high_score= int(data.read())
        self.goto(-20, 270)
        self.color("white")
        self.update_scoreboard()
        self.hideturtle()
        self.penup()

    def update_scoreboard(self):
        self.clear()
        self.write(f"Score: {self.score} High Score: {self.high_score}" , align=ALIGNMENT,font=FONT)

    def score_update(self):
        self.score+=1
        self.update_scoreboard()

    def reset(self):
        if self.score> self.high_score:
            self.high_score= self.score
            with open("data.txt",mode="w") as data:
                data.write(f"{self.high_score}")

        self.score=0
        self.update_scoreboard()