import random

choices = ["Rock", "Paper", "Scissors"]

computer = random.randint(0, 2)

option1 = int(input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors: "))

print("You chose:", choices[option1])
print("Computer chose:", choices[computer])

if option1 == computer:
    print("You have drawn!")

elif option1 == 0 and computer == 2:
    print("You have won!")

elif option1 == 1 and computer == 0:
    print("You have won!")

elif option1 == 2 and computer == 1:
    print("You have won!")

else:
    print("You have lost!")





