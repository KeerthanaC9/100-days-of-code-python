"""understanding the offset and appending items to lists"""

"""list is a data structure, way of organising and storing data in python. we have seen 
ways of storing single pieces of data, that was done through the simple variable where we had a = 3 be it a numeb ror a string.
we want to store grouped peices of data , data that has somesort of connection with each othre. for isnatcn sotre all the name
of the states in teh us. so you may have a varibale sates and then a list of all the states. you may also want order in your lists,. for instance
storing all the people in a virtual queue. you want to be able to keep hodl of the order inwhich the y joing the queu. 
"""


fruits = ["item1£, £item2"] # can be of any datatype they can also be mixed you can store strings togetehr with numebrs or a set of booleans. 

fruits = ["cherry", "Apple", "Pear"]

states_of_america = ["Delaware", "Pennsylvania", "sdfsdf", "abcdef"]
# you can use lists to store many pieces of related data, but htey also have an order. order is determiend 
#by ordr in the list so first peice of datais delaware. 
# to see which state joined first
print(states_of_america[0]) # 0 us rh index and the first peice fo data i want to pritn

"""you can use negative index -2 which starts starts counting from the end of the list. """
print(states_of_america[-1]) # abcdef

"""you can also change items in lsit usng a simular code, get hol dof the item you want to change and call its index and the assign to the new name"""
states_of_america[0] = "Del"
print(states_of_america)

""" you can also add item to the list, every addition gets added to the end of the list. """
states_of_america.append("Angelaland")
print(states_of_america)

states_of_america.extend(["ab", "cd"])
print(states_of_america) 
"""you can use this to add a bunch of items to the list"""


"""use the python documentation 5. data structures for different functiona."""

