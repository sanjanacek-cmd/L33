print("welcome to the dice game!")

import random

player1 = 0
player2 = 0

for i in range(5):
    print(i + 1)

    dice1 = random.randint(1,6)
    dice2 = random.randint(1,6)

    print("player 1 rolled the dice:", dice1)
    print("player 2 rolled the dice", dice2)

    if dice1 > dice2:
        print("player 1 wins this round")
        player1 += 1

    elif dice2 > dice1:
        print("player 2 wins this round")
        player2 += 1

    else:
        print("its a tie")


print("final score")
print("player 1:", player1)
print("player 2:", player2)

if player1 > player2:
    print("player 1 wins the game!!")
elif player2 > player1:
    print("player 2 wins the game!!")
else:
    print("the game is a tie!!")






























