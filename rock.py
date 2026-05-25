import random

print("\n\t1: Rock")
print("\t2: Paper")
print("\t3: Scissors")

# Computer chooses randomly
computer = random.randint(1, 3)

# Player input
player = int(input("Please choose 1, 2, or 3: "))

# Game logic
if player == computer:
    print("Tie! No winner.")

elif player == 1 and computer == 3:
    print("You win! Rock beats Scissors.")

elif player == 1 and computer == 2:
    print("You lose! Paper beats Rock.")

elif player == 2 and computer == 1:
    print("You win! Paper beats Rock.")

elif player == 2 and computer == 3:
    print("You lose! Scissors beats Paper.")

elif player == 3 and computer == 2:
    print("You win! Scissors beats Paper.")

elif player == 3 and computer == 1:
    print("You lose! Rock beats Scissors.")

else:
    print("Invalid input, try again!")