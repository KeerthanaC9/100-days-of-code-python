""" what we have not done so far is check for multiple conditions in same line of code

if condition1 & condition2 & condition3: 
  do this
else: 
  do this
"""

"""
A and B
C or D 
not E
"""

""" add a sepapre price categroie for the roller coaser example for people aged betwwen 45 and 55 and those 
people who get to ride for free"""

height = float(input("what is your height"))
bill = 0 # set the bill to the price they are going to pay 
if height > 120: 
    print("you can ride the roller coaster")
    age = int(input("what is your age"))
    if age < 12: # age less than 12
        bill = 5
        print("please pay £5")
    elif age <= 18: # age between 12 an 18
        bill = 7
        print("Please pay $7")
    elif age >= 45 and age <= 55: # simpler way of writing this expression :elif  45 <= age <= 55: but it is not easy to understand so use and
        print("everything is going to be ok, have a free ride on us ")
    else:  # everyone else let's add another ellif above instrad of finishing with elif you can skip the rest if condition is met
        bill = 12
        print("Please pay £12")
    photos = input("would you like photos? Please enter Y or N") 
    if photos == "Y":
            bill = bill + 3
            print(f"Your final bill is {bill: .2f}")
            #add 3 pounds to bill - create a variable called bill 
        
else: 
    print("you cannot ride the roller coaster")
