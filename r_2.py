import random as r
nums = r.randint(1,10)
guess = int(input("Guess a number:"))

if guess == nums:
    print("Correct guess")
else:
    print("Wrong guess")
