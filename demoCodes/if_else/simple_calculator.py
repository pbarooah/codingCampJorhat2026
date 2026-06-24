number1 = float(input("Enter number 1: "))
number2 = float(input("Enter number 2: "))
operator = input("Enter the operation (+, -, *)") 
if operator=="+":
    result = number1+number2
else:
    if operator=="-":
        result = number1 - number2
    else:
        if operator=="*":
            result=number1*number2
        else:
            result = 'Unknown operator provided'

print(result)
print("i am done")
