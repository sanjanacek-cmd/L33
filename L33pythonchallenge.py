import random

number = random.randint(1,50)

while True:
    guess = int(input("guess the number"))
    if guess == number:
        print("Your correct!!")
        break
    elif guess < number:
        print("too low!!!")
    else:
        print("too high")



































