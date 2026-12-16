""" in addition to their height we also need to check their age for the 
rollercoaster if <=18 £7  , > 18 £12 if someoen is over 18 years old they should be paying adult price 
of 12 pounds if nto they should be paying 7 pounds. we now need to represent this extra condition  """

"""Nested if/else 
once the first condition is passed we can check for aother condition its not like if else with just yes or no

if condition: 
    if another condition: 
        do this - in order for this two happen both conditiosn should be true 
    else: 
        do this - in order for this to happen the first condition must be true the second should be false
else: 
    do this - the computer essentially looks at larger picture whihc is the first conditon 
    and decides wheterh it should go to the last else blco  or if it should go to the nested block inside the if statemtn. """


input_height = int(input("what if your height"))


if input_height >= 120: 
    print("you can ride the rollercoaster")
    input_age = int(input("what is your age"))
    if input_age <= 18:
        print("you pay £7")
    else: 
        print("you pay £12")
else: 
    print("you cannot ride")

    """ the nested condiiton block will only be checked if the first condition is true """

    """ new challenge the boss comes over and says there are more price tiers < 12 £5, 12-18 £7, > 18 £12
    if you are less than 12 years old you pay 5 if you 12-18 you pay 7 and over 18 is 12"""

    """ there are three possibilitea we can use something called elif to rep this 
    
 if condition1: 
    do A
 elif condition2: 
    do B
else: 
    do this

    we can add as many elif conditions as we want, we can check for condition 1, if that;s 
    true then do A, but if that is not true then we can continue checking for condition 2, if condition 2
    is true then qe can do b, and finally if none fo those conditions are true we can do the final thing 
    
    """

height = int(input("please enter your height"))

if height > 120: 
    print("you can ride")
    age = int(input("what is your age"))
    if age <= 12:
        print("you pay £5")
    elif age <= 18:
        print("you pay £7")
        # you can conditnue adding elif statemetn like elif age > 22 then do this
    else: 
       print("you pay £12")
else: 
    print("you cannot ride")