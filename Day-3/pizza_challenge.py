"""the goal is to create a python pizza delivery program, and the program is going to
automatically calculate the bill for the user based on a number of options, so the user is going ot be 
asked three questions in the form of an input.  adn we can run through the program as it is just to see that in action 
"""


print("Welcome to Python Pizza Deliveries")

size = input("What size pizza do you want? S, M or L: ")
bill = 0

if size == "S":
    bill = 15
elif size == "M":
    bill = 20
else:
    bill = 25

pepperoni = input("Would you like pepperoni on your pizza? Y or N: ")

if pepperoni == "Y":
    if size == "S":
        bill += 2
    else:
        bill += 3

extra_cheese = input("Do you want extra cheese? Y or N: ")

if extra_cheese == "Y":
    bill += 1

print(f"Your total bill is £{bill:.2f}")




      

