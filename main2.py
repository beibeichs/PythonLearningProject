#calculator
operator = input("which operator do you want to use:")
number1 = float(input("first number:"))
number2 = float(input("second number:"))

if operator == "+":
    print(number1 + number2)
elif operator == "-":
    print(number1 - number2)
elif operator == "*":
    print(number1 * number2)
elif operator == "/":
    print(number1 / number2)
else:
    print("you are making mistake")