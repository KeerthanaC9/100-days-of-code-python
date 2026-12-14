#name = input("what is your name?")
# give the result of the action a name, it assign the input user 
# typed to a variable
#print(name)
#almost like we saved the data to name
# name is a variable e.g. James = 012345 james is the varibale and can 
# can be called later
# also variable can be changed 
name = "Jack"
print(name)

name = "Angela"
print(name)

# how many charcters are in the nam ethat user types in using the input function 
#can you calculate how many characters ther are in the name tha they type in
#query is how to find lenghth of string in python
#len() function 

name = input("what is your name?")
print(len(name))

print(len(input("what is your name?")))

username = input("what is your name?")
length = len(username)

print(length)

# task about milk and juice glass 1 is milk glass 2 is juice but we need to swap it withou
#using the words juice and milk

glass1 = "milk"
glass2 = "juice"

temp = glass1
glass1 = glass2
glass2 = temp
print(glass1)