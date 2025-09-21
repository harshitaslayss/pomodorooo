import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

choices= [rock, paper, scissors]
#0- rock
#1- paper
#2- scissors

user_choice= int(input("Choose 0 for rock, 1 for paper and 2 for scissors: "))
computer_choice= random.randint(0,2)

print("Your choice")
print(choices[user_choice])

print("computer's choice")
print(choices[computer_choice])

#rock beats scissors
if user_choice==0 and computer_choice==2:
    print("You win")
elif user_choice==2 and computer_choice==0:
    print("You lose")
#paper beats rock
if user_choice==1 and computer_choice==0:
    print("You win")
elif user_choice==0 and computer_choice==1:
    print("You lose")
#scissors beat paper
if user_choice==2 and computer_choice==1:
    print("You win")
elif user_choice==1 and computer_choice==2:
    print("You lose")

#draw cases
if user_choice==computer_choice:
    print("It's a draw")
