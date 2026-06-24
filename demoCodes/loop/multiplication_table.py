import numpy as np
number = int(input("Enter a number to show its multiplication table: "))
print(" I will now print the values of (number times n), for n=1,2,....,10")
print("***** start ******")
for i in np.arange(1,11,1):
    print(number * i)
print("****** end *****")    