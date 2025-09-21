from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

money_machine= MoneyMachine()
coffee_maker= CoffeeMaker()
machine_on= True

menu= Menu()

while machine_on:
    drink_choice= input(f"What would you like? ({menu.get_items()}): ")
    if drink_choice.lower()== "off":
        machine_on= False
    elif drink_choice.lower()== "report":
        coffee_maker.report()
        money_machine.report()
    else:
        drink_choice= menu.find_drink(drink_choice)
        if coffee_maker.is_resource_sufficient(drink_choice):
            if money_machine.make_payment(drink_choice.cost):
                coffee_maker.make_coffee(drink_choice)






