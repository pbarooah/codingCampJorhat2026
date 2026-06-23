# created by Ansuma Boro
# modified by Prabir Barooah, replaced elif's by
# nested if-else's
# Exercise for students: modify to handle the "division by 0" case 
number1 = float(input("Enter number 1: "))
number2 = float(input("Enter number 2: "))

operator = input("Enter the operation (+, -, *, /): ")

if operator == '+':
    print("Answer: ",str(number1 + number2))
else:
    if operator == '-':
        print("Answer: ",str(number1 - number2))
    else:
        if operator == '*':
            print("Answer: ",str(number1*number2))
        else:
            if operator == '/':
                print("Answer: ",str(number1/number2))
            else:
                print("Invalid operator")
