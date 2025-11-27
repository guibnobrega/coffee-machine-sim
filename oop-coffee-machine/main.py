from menu import Menu, MenuItem
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine
import os

def give_options():
    """give the different options of coffe to the user to choose"""

    user_chosen = ""
    while (user_chosen != "espresso" and user_chosen != "latte" and user_chosen != "cappuccino"
           and user_chosen != "report" and user_chosen != "off"):
        user_chosen = input("What would you like? (espresso/latte/cappuccino): ").lower()

        if (user_chosen != "espresso" and user_chosen != "latte" and user_chosen != "cappuccino"
           and user_chosen != "report" and user_chosen != "off"):
            print("Sorry that drink is not available.")

    return user_chosen


def clear_console():
    """Clear the console based on the operating system(for better readability)"""
    os.system('cls' if os.name == 'nt' else 'clear')
 


def coffee_machine():
    """main function to run the coffee machine program"""
    machine = CoffeeMaker()
    financial_unit = MoneyMachine()
    options = Menu()
    status = "on"
    while status == "on":
        type_of_coffe = give_options()  # Prompt user by asking “ What would you like? (espresso/latte/cappuccino): ”

        drink = options.find_drink(type_of_coffe)

        if type_of_coffe == "report":  # Print report of all coffe machine resources
            machine.report()
            financial_unit.report()

        elif type_of_coffe == "off":  # Turn off the Coffee Machine by entering “ off ” to the prompt.
            status = "off"

        elif machine.is_resource_sufficient(drink):  # Check resources are sufficient to make drink order
            # drink = options.find_drink(type_of_coffe)

            if financial_unit.make_payment(drink.cost):  # Check transaction successful
                machine.make_coffee(drink)  # Make coffe
            else:
                print(f"""The amount inserted is not enough to buy a {type_of_coffe} that costs {drink.cost}.
                         Your money will be refunded.""")

    clear_console()
coffee_machine()

