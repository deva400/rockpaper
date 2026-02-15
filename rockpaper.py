#rock paper scissors game

import random



rock = """
    _______
---'   ____)
        (_____)
        (_____)
        (____)
---.__(___)
"""

paper = """
    _______
---'   ____)____
            ______)
            _______)
            _______)
---.__________)


"""


scissors = """
        ______
    ---' _____)___
            _______)
        __________)
      (____)
---.__(___)

"""

user_choice = int(input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors.\n"))
print("You chose:")

camputer_choice = random.randint(0, 2)

print("Computer chose:")

if user_choice == 0:
    print(rock)
elif user_choice == 1:
    print(paper)
elif user_choice == 2:
    print(scissors)
else:
    print("Invalid choice. You lose!")
    exit()

if camputer_choice == 0:
    print(rock)
elif camputer_choice == 1:
    print(paper)
elif camputer_choice == 2:
    print(scissors)

if user_choice == camputer_choice:
    print("It's a draw!")

elif (user_choice == 0 and camputer_choice == 2) or (user_choice == 1 and camputer_choice == 0) or (user_choice == 2 and camputer_choice == 1):

    print("You win!")
else:
    print("You lose!")

