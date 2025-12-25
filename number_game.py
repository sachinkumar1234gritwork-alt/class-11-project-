import random

number = random.randint (1, 100)
Guess = 0 

print("Guess the  number between 1 and 100"  )

while Guess != number:
    Guess = int (  input("enter your Guess: ") )

    if Guess > number :
        print(" too high")
    elif Guess < number :
        print("too low ")
    else:
        print("🎉 Correct! You guessed the number: ")


