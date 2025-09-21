
MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}



water= 300
milk= 200
coffee= 100
money= 0

is_on= True

def switch_off():
    global is_on
    is_on= False
    exit()


def choose_drink():
    choice= input("What would you like? (espresso/latte/cappuccino): ")
    if choice.lower()== "espresso":
        make_espresso()
    elif choice.lower()== "latte":
        make_latte()
    elif choice.lower()=="cappuccino":
        make_cappuccino()
    elif choice.lower()== "report":
        print_report()
    elif choice.lower()== "off":
        switch_off()
    else:
        print("Invalid choice")


def make_espresso():
    global water
    global coffee
    if water < 50:
        print("Sorry, there isn't enough water.")
    elif coffee < 18:
        print("Sorry, there isn't enough coffee.")
    else:
        water -= 50
        coffee -=18
        insert_coins(1.5)

def make_latte():
    global water
    global coffee
    global milk
    if water < 200:
        print("Sorry, there isn't enough water.")
    elif milk< 150:
        print("Sorry, there isn't enough milk.")
    elif coffee < 24:
        print("Sorry, there isn't enough coffee.")
    else:
        water -= 200
        coffee -=24
        milk-= 150
        insert_coins(2.5)


def make_cappuccino():
    global water
    global coffee
    global milk
    if water < 250:
        print("Sorry, there isn't enough water.")
    elif milk < 100:
        print("Sorry, there isn't enough milk.")
    elif coffee < 24:
        print("Sorry, there isn't enough coffee.")
    else:
        water -= 250
        coffee -= 24
        milk -= 100
        insert_coins(3)


def print_report():
    global water
    global coffee
    global milk

    print(f"Water: {water}ml")
    print(f"Milk: {milk}ml")
    print(f"Coffee: {coffee}g")
    print(f"Money: ${money}")


def insert_coins(amt):
    global money
    print("Please insert coins.")
    quarters= int(input("How many quarters?: "))
    dimes= int(input("How many dimes?: "))
    nickels= int(input("How many nickels?: "))
    pennies= int(input("How many pennies?: "))

    total = quarters*0.25  + dimes*0.1 + nickels*0.05 + pennies*0.01

    if total >= amt:
        change= round(total- amt, 2)
        print(f"Here is ${change} dollars in change.")
        money+= amt
        make_coffee()
    else:
        print("Sorry that's not enough money. Money refunded.")

def make_coffee():
    print("Here is your coffee. Enjoy!")

while is_on:
    choose_drink()













