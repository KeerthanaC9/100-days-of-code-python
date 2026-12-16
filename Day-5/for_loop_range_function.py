""" we will not alwyas be working with lists and using for loops , sometimes we may want to use a list that is completley 
independdent of lists """

"""range function is useful if you want to geenrtae a range of numbers you want to loop through

this is the sytnax: 

for number in range(a,b):
  print(number)

  instead of loooping thgouh a liast we define how our loop is going to work by creating a rnage 
  in this case i'm creating a range between a nd b and then i'm goignto get a hold of each numebr in that range and do something with it
  range function alone does not work it needs to be used in conjucntion with the for loop or another in thsi case it is the for loop 
"""

for number in range(1, 11, 3):
 print(number) # does not print out the last number which is 10 if we do (1, 10) we do (1, 11), 
    #"""by defualt the range() function will step through all the numbers from start to end and and it will increase by 1, 
    #if you want to increase by any other numebr then you have to add another comma to the end of it to sepcify hwo large you 
    # want the step to be  (1, 10, 3 )"""

    #How can we add up all the numbers from 1 to 100"""
total = 0
for num in range(1, 101):
        total += num
print(total)