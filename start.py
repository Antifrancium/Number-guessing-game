import random
while True:
    try:
        num1 = input("Enter a number to set the minimum range: ")
        num1 = int(num1)
        break
    except ValueError:
        print("Enter a valid number.")
while True:        
    try:
        num2 = input("Enter a number to set the maximum range: ")
        num2 = int(num2)
        break
    except ValueError:
        print("Enter a valid number.")
rng = random.randint(num1, num2)
attempts = 0

while True:
    guess = input("Enter your guess between 1 and 100: ")
    try:
        guess = int(guess)
    except ValueError:
        print("Enter a valid number")
    else:
        if guess < num1 or guess > num2:
            print("Please enter a number between the given range.")
        elif guess < rng:
            attempts += 1
            print("Too LOW")
        elif guess > rng:
            attempts += 1
            print("Too HIGH")
        else:
            attempts += 1
            print(f"Correct the answer was {rng}. It took you {attempts} attempts to guess.")
            break
