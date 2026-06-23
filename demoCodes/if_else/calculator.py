number1 = int(input("Enter number 1: "))
number2 = int(input("Enter number 2: "))

operator = input("Enter the operation (+, -, *, /): ")

if operator == '+':
    print(f"Answer: {number1 + number2}")
elif operator == '-':
    print(f"Answer: {number1 - number2}")
elif operator == '*':
    print("Answer:", number1 * number2)
elif operator == '/':
    print("Answer:", number1 / number2)
else:
    print("Invalid operator")
