""" For Loop 

for item in list_of_items:
  # Do something to each item

  with this we can go through each item in a list and perform an action on each individual item
"""

fruits = ["Apples", "Peach", "Pear"]

# if we want to access each item in the list separately and print each one out we use a for loop 

for fruit in fruits:
    print(fruit)
    print(fruit + "pie")
#print(fruits)

    # loops through each of the fruit in the list and prints it out 
    # the first time it runs fruit = apple, secodn time fruit = apple, thrid, fruit = peach
    # it assigns the variable named fruti to each of the items. 
    # prints out apple then apple + pie then it goes to the next item and does the same
    # ientation is very important inside outside for loop, if it indented then it inside the for loop #
    # if i PUT PRINTS FRUITS outside the loop then it goes thorugh the loop once and finally pritns the list of frutis 