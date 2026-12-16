print("Welcome to Treasure Island\nYour mission is to find the treasure.")
direction = input("You are at a crossroad. Where do you want to go?\nType left or right")

if direction == "left":
    print("You've come to a lake. There is an island in the middle of the lake.")
    option_to_cross = input("Please select what you want to do. Type wait for a boat or Type swim to swim across")
    if option_to_cross == "wait":
        print("You arrive at the island. There is a house with 3 doors. One is red, one yellow, and one blue which one do you choose")
        door_colour = input("which colour do  you choose? type red, yellow or blue")
        if door_colour == "red" or door_colour == "blue":
         print("Game over") 
        else:
         print("you win") 
    else: 
        print("game over")
else: 
    print("game over")


"""
think about no matter which version they type lower case r for right or upper case R how are 
we going to catch their command essentially. 
"""