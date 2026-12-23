import random

def roll_dice(sides=6):
    return random.randint(1, sides)

while True:
    try:
        count = int(input("\nHow many dice to roll? "))
        sides = int(input("How many sides on each die? (6 is normal): "))
    except ValueError:
        print("Please enter valid numbers:")
        continue

    if count < 1 or sides < 2:
        print("Roll at least 1 die, and each die needs at least 2 sides.")
        continue    

    rolls = [roll_dice(sides) for _ in range(count)]

    for i, value in enumerate(rolls, 1):
        print(f"Dice {i}: {value}")

    print("Total:", sum(rolls))

    if input("Roll again? (y/n): ").lower() != "y":
        print("Goodbye!")
        break