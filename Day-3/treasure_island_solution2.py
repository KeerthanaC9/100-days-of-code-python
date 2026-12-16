print("Welcome to treasure island.")
print("Your mission is to find the treasure.")
choice1 = input('you\'re at a cross road, where do you want to go? Type "left" or "right".\n').lower()
# if the user types right, Right, or RIGHT it shuld all be conevrted to lower case
if choice1 == "left": #or choice1 == "LEFT" but in terms of succisntess .lower()
    choice2 = input('you\'ve come to a lake, there is an island in the middle of the lake. type "wait" to wait for a boat or type "swim"\n').lower()
    if choice2 == "wait":
        choice3 = input("you arrive at the island unharmed, there is a house with three doors, one red, one yellow and one blue. which colour do you choose?\n").lower()
        if choice3 == "red":
            print("room full of fire, Game over")
        elif choice3 == "yellow":
            print("you found the treasure you win")
        elif choice3 == "blue":
            print("you enter a room full of beasts. Game over") # use elif if you want each choide to have different outcome
            # you use if elif and else. if you wanted to give same feedback you can jsut use if and else. 
        else: 
            print("you chose a door that does not exist. game over")

    else: 
        print("You got attacked by an angry shark, Game over")
else:
    print("You fell into the hole. Game over")
# choice 2 must be indented inside if statement. thsi mean taht onyl when the choidce fro the frist question 
# was left doa ctually pormpt them for na input and let them contue the story. 



#when we put double quotes aorudn left and right it interpets as code. 
#we can do this put a clsoe strign inside a set of doubel quotes, we can use single quotes around the text 
#print('She said: "Hello".')
# if you are using you're instaed of you are use \ which is used as an escape smbol