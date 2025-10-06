import random
comp = random.randint(1,50)
print("------- Number Guessing Game -------") 
print("The Number is Between 1-50")
while 1:
    user = int(input("Enter your Guess: "))
    if user == comp:
        print("Congrats! You Won")
        break
    else:
        print("Sorry! You Lose")
        print(f"The Number is higher than {user}" if user <comp else f"The Number is less than {user}")
print("-----------------------------------")

