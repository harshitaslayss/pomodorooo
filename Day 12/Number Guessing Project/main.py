from art import logo
import random

def choose_random_number():
    random_number= random.randint(1,100)
    return random_number

def easy_level(answer):
    global game_over
    attempts= 10
    while attempts>0 and not game_over:
        print(f"You have {attempts} attempts remaining to guess the number.")
        guess= int(input("Make a guess: "))
        if guess== answer:
         game_over= True
         print(f"You got it! The answer was {answer}.")
        elif guess< answer:
         print("Too low.")
         attempts -=1
        elif guess> answer:
         print("Too high.")
         attempts-=1
    if attempts==0:
        print("You've run out of guesses. Refresh the page to run again.")

def hard_level(answer):
    global game_over
    attempts = 5
    while attempts > 0 and not game_over:
        print(f"You have {attempts} attempts remaining to guess the number.")
        guess = int(input("Make a guess: "))
        if guess == answer:
            game_over = True
            print(f"You got it! The answer was {answer}.")
        elif guess < answer:
            print("Too low.")
            attempts -= 1
        elif guess > answer:
            print("Too high.")
            attempts -= 1
    if attempts==0:
        print("You've run out of guesses. Refresh the page to run again.")





print(logo)
print("Welcome to the Number Guessing Game!\n"
      "I'm thinking of a number between 1 to 100.")
game_over= False

random_answer= choose_random_number()

difficulty_level= input("Choose a difficulty. Type 'easy' or 'hard': ")
if difficulty_level== "easy":
    easy_level(answer=random_answer)
else:
    hard_level(answer=random_answer)



