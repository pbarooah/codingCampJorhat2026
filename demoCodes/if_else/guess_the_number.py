secret_number = 6

guessed_number = int(input("Guess the number(hint: number is between 1 and 10): "))

if secret_number == guessed_number:
    print("\nCongratulations!!!! You have guessed the number.")
else:
    print("\nWrong!!! Better luck next time!")
