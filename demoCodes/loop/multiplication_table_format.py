import numpy as np
number = int(input("Enter the number to show its multiplication table: "))
for i in np.arange(1,11,1):
    print(number, "x", i, "=", number*i)