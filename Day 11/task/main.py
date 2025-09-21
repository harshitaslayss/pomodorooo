import random
from art import logo


def allot_card_randomly():
    """returns a random card from the list"""
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    return random.choice(cards)


def sum_cards(cards):
    """returns the sum of the list of cards"""
    if sum(cards) == 21 and len(cards) == 2:
        return 0

    if 11 in cards and sum(cards) > 21:
        cards.remove(11)
        cards.append(1)

    return sum(cards)

def compare_score(user_scoree, comp_scoree):
    if user_scoree== comp_scoree:
        print("It's a draw.")
    elif comp_scoree==0:
        print("BLACKJACK! Opponent wins.")
    elif user_scoree==0:
        print("BLACKJACK! You win.")
    elif user_scoree>21:
        print("You went over. You lose.")
    elif comp_scoree>21:
        print("Opponent went over. You win.")
    elif comp_scoree> user_scoree:
        print("You lose.")
    else:
        print("You win.")

def play_game():
    print(logo)
    user_deck= []
    comp_deck= []
    comp_score= -1
    user_score= -1
    is_game_over= False

    for _ in range(2):
        user_deck.append(allot_card_randomly())
        comp_deck.append(allot_card_randomly())

    while not is_game_over:
        user_score= sum_cards(user_deck)
        comp_score= sum_cards(comp_deck)
        print(f"\nYour cards: {user_deck}, current score: {user_score}")
        print(f"Computer's first card: {comp_deck[0]}")


        if user_score==0 or comp_score==0 or user_score>21:
            is_game_over= True
        else:
            user_choice= input("\nType 'y' to get another card, type 'n' to pass: ")
            if user_choice== "y":
                user_deck.append(allot_card_randomly())
            else:
                is_game_over= True

    while comp_score!=0 and comp_score<17:
        comp_deck.append(allot_card_randomly())
        comp_score= sum_cards(comp_deck)

    print(f"\nYour final deck: {user_deck}, your final score: {user_score}")
    print(f"Opponent's final deck: {comp_deck}, your final score: {comp_score}")

    compare_score(user_score,comp_score)

while input("\nDo you want to play the Blackjack game? Type 'y' for yes and 'n' for no: ")== "y":
    print("\n"*20)
    play_game()




