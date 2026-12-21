def calculate(a, b, op):
    if op == "+":
        return  a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/":
        return a / b if b != 0 else "You cannot divide by zero"
    if op == "%":
        return a % b if b != 0 else "You cannot divide by zero"
    if op == "**":
        return a ** b
    return "Incorrect Operator"

while True:
    try:
        a = float(input("First number: "))
        op = input("Operator (+ - * / % **): ")
        b = float(input("Second number: "))
        print("Result:", calculate(a, b, op))
    except ValueError:
        print("Enter the correct number")

    if input("Do you want to calculate again? (y/n): ").lower() !="y":
        break