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
    "money": 0
}

temp = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
    "money": 0
}
#TODO: 1. Print the report of all the resources
def report():
    print(f"Water: {resources["water"]}")
    print(f"Milk: {resources["milk"]}")
    print(f"Coffee: {resources["coffee"]}")
    print(f"money: {resources["money"]}")

def calc_report(coffee):
    for key in MENU[coffee]["ingredients"]:
        temp[key] -= MENU[coffee]["ingredients"][key]
        if resources[key] < 0:
            print(f"Sorry there is not enough {key}.")
            return False
        temp["money"] += MENU[coffee]["cost"]
    return temp

def coins(coffee):
    quarters = int(input("How many quarters?")) * 0.25
    dimes = int(input("How many dimes?")) * 0.1
    nickels = int(input("How many nickels?")) * 0.05
    pennies = int(input("How many pennies?")) * 0.01
    total = quarters + dimes + pennies + nickels
    if total >= MENU[coffee]["cost"]:
        change = total - MENU[coffee]["cost"]
        print(f"Here is ${change} in change.")
        print(f"Enjoy your {coffee} ☕!")
        return True
    else:
        print("Sorry that's not enough money. Money refunded.")
        return False

ON = True
while ON:
    what = input("What would you like? (espresso/latte/cappuccino): ")
    if what == "report":
        report()
    elif what == "espresso" or what == "latte" or what == "cappuccino":
        check = calc_report(what)
        if not check:
            continue
        print("Please insert coins.")
        keep = coins(what)
        if keep:
            resources = check
    elif what == "off":
        ON = False