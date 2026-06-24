# Python program to find a number
# bigger than a given number, if it exsists,
# among a list of numbers
import numpy as np
numbers = np.array([10, 270, -3.0, 45, 34.8, 92])

# Assume first number is the biggest
biggest = numbers[0]

for number in numbers:
    if number > biggest:
        biggest = number

# Displaying the result
print("The biggest number is:", biggest)