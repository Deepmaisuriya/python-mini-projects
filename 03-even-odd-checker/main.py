def check(num):
    if num % 2 == 0:
        return f"{num} is an Even number."
    return f"{num} is an Odd number."

while True:
    value = input("Enter a number (or 'q' to quit): ")

    if value.lower() == "q":
        print("Goodbye!")
        break

    try:
        print(check(int(value)))
    except ValueError:
        print("Please enter a valid integer.")
        