""" modulo operator is % . it does inbetween two number 10 % 5 , 10 / 5 = 2 , it is a binary operator
and it works out what is the remainder after the division so 10 / 5 is 2  no remainder
therefore 10 % 5 = 0, whereas 10 % 3 = 1"""

"""coding challenge to check whether the number inserted in input area is odd or even"""

user_input = int(input("please enter a number"))

if user_input % 2 == 0:
    print("number is even")
else: 
    print("number is odd")