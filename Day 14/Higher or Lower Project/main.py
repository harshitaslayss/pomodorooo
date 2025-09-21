import art
import game_data
import random

chosen_choices= []

def choose_random(sample_list):
    random_choice = random.choice(sample_list)
    if random_choice not in chosen_choices:
        chosen_choices.append(random_choice)
        return random_choice
    else:
        choose_random(sample_list)

score=0
game_over= False
A= choose_random(game_data.data)
while not game_over:
    B= choose_random(game_data.data)
    print(art.logo)
    print(f"Compare A: {A['name']}, a {A['description']} from {A['country']}.")
    print(art.vs)
    print(f"Against B: {B['name']}, a {B['description']} from {B['country']}.")

    guess = input("Who has more followers? Type 'A' or 'B': ")
    if guess== "A" and A['follower_count'] > B['follower_count']:
        score+=1
        print(f"You're right! Current score: {score}")
        A=B
    elif guess== "B" and B['follower_count'] > A['follower_count']:
        score+=1
        print(f"You're right! Current score: {score}")
        A=B
    else:
        game_over= True
        print("\n"*20)
        print(art.logo)
        print(f"Sorry, that's wrong. Final score: {score}")





