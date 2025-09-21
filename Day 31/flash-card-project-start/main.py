import random
from tkinter import *
import pandas

BACKGROUND_COLOR = "#B1DDC6"
RIGHT_IMAGE= r"C:\Users\Harshita\PycharmProjects\100 Days of Code - The Complete Python Pro Bootcamp\Day 31\flash-card-project-start\images\right.png"
WRONG_IMAGE= r"C:\Users\Harshita\PycharmProjects\100 Days of Code - The Complete Python Pro Bootcamp\Day 31\flash-card-project-start\images\wrong.png"
CARD_FRONT= r"C:\Users\Harshita\PycharmProjects\100 Days of Code - The Complete Python Pro Bootcamp\Day 31\flash-card-project-start\images\card_front.png"
DATA_FILE= r"C:\Users\Harshita\PycharmProjects\100 Days of Code - The Complete Python Pro Bootcamp\Day 31\flash-card-project-start\data\french_words.csv"
CARD_BACK= r"C:\Users\Harshita\PycharmProjects\100 Days of Code - The Complete Python Pro Bootcamp\Day 31\flash-card-project-start\images\card_back.png"
LANGUAGE_TEXT= ["Arial", 40, "italic"]
WORD_TEXT= ("Arial", 60, "bold")
#-----------------------------------------------------------------------------------------------------------
try:
    data= pandas.read_csv("data/words_to_learn.csv")
except FileNotFoundError:
    original_data= pandas.read_csv("data/french_words.csv")
    fr_to_eng= original_data.to_dict(orient="records")
else:
    fr_to_eng= data.to_dict(orient="records")

word={}

def random_word():
    global word,flip_timer
    screen.after_cancel(flip_timer)
    word= random.choice(fr_to_eng)
    flashcard.itemconfig(card_title,text="French",fill="black")
    flashcard.itemconfig(card_text, text=word["French"],fill="black")
    flashcard.itemconfig(card_background,image= card_front_img)
    flip_timer= screen.after(3000, flip_card)

def flip_card():
    global word
    flashcard.itemconfig(card_title, text="English",fill="white")
    flashcard.itemconfig(card_text,text=word["English"],fill="white")
    flashcard.itemconfig(card_background,image=card_back_img)

def is_known():
    fr_to_eng.remove(word)
    data= pandas.DataFrame(fr_to_eng)
    data.to_csv("data/words_to_learn.csv",index=False)
    random_word()


#-----------------------------------------------------------------------------------------------------------
screen= Tk()
screen.title("FlashCard Vocab")
screen.config(padx=50, pady=50,bg=BACKGROUND_COLOR)

flip_timer= screen.after(3000, flip_card)

flashcard= Canvas(width=800,height=526)
card_front_img = PhotoImage(file=CARD_FRONT)
card_back_img= PhotoImage(file= CARD_BACK)
card_background= flashcard.create_image(400,263,image=card_front_img)
card_title= flashcard.create_text(400,150,text="",font=("Arial",40,"italic"))
card_text = flashcard.create_text(400,263,text="",font=WORD_TEXT)

flashcard.config(background=BACKGROUND_COLOR,highlightthickness=0)
flashcard.grid(row=0,column=0,columnspan=2)


wrong_img= PhotoImage(file=WRONG_IMAGE)
wrong_button= Button(image=wrong_img,highlightthickness=0,command=random_word)
wrong_button.grid(row=1, column=0)

right_img= PhotoImage(file=RIGHT_IMAGE)
right_button= Button(image=right_img,highlightthickness=0,command=is_known)
right_button.grid(row=1,column=1)
random_word()






screen.mainloop()
