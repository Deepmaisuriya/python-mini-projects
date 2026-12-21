import random

def play():
    number = random.randint(1, 100)
    attempts = 0
    print("\nGuess a number between 1 and 100.")

    while True:
        try:
            guess = int(input("Your guess: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        attempts += 1

        if guess < number:
            print("Too low!")
        elif guess > number:
            print("Too high!")
        else:
            print(f"Correct! You got it in {attempts} attempts.")
            break

while True:
    play()
    if input("Play again? (y/n): ").lower() != "y":
        print("Thanks for playing!")
        break