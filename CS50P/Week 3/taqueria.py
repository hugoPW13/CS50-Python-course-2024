felipe = {
    "Baja Taco": 4.25,
    "Burrito": 7.50,
    "Bowl": 8.50,
    "Nachos": 11.00,
    "Quesadilla": 8.50,
    "Super Burrito": 8.50,
    "Super Quesadilla": 9.50,
    "Taco": 3.00,
    "Tortilla Salad": 8.00
}

taco = 0

while True:
    try:
        phill = input("Item: ").title()
        if phill in felipe:
            taco += felipe[phill]
            print("Total: $", end="")
            print("{:.2f}".format(taco))
    except EOFError:
        print()
        break

