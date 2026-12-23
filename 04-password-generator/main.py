import secrets
import string

def generate_password(length, use_letters=True, use_digits=True, use_symbols=True):
    characters = ""
    if use_letters:
        characters += string.ascii_letters
    if use_digits:
        characters += string.digits
    if use_symbols:
        characters += string.punctuation

    if not characters:
        return None

    return "".join(secrets.choice(characters) for _ in range(length))

def ask_yes_no(question):
    return input(question + " (y/n): ").lower() == "y"

while True:
    try:
        length = int(input("\nEnter password length: "))
    except ValueError:
        print("please enter a valid number.")
        continue

    if length < 4:
        print("Length must be at least 4.")
        continue

    letters = ask_yes_no("Include letters?")
    digits = ask_yes_no("Include numbers?")
    symbols = ask_yes_no("Include symbols?")

    password = generate_password(length, letters, digits, symbols)

    if password is None:
        print("Choose at least one character type.")
    else:
        print("Generated Password:", password)

    if input("Generate another? (y/n:) ").lower() !="y":
        print("Goodbye!")
        break