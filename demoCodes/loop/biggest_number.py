# Python program to find the biggest number
# among a list of numbers
import numpy as np
numbers = np.array([1, 2.7, 3.0, -4, 34.8, 67])
count = len(numbers)

# Assume first number is the biggest
biggest = numbers[0]

for number in numbers:
    if number > biggest:
        biggest = number

# Displaying the result
print("The biggest number is:", biggest)