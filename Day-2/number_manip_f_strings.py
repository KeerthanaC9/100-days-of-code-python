# we would like to round it nearest whole numebr or specigied numebr of deciml places
bmi = 84 / 1.65 ** 2
print(int(bmi)) #30
# this is called flooeing to the lowest whole numebr, but
# thats not quite what we want

# we wnat the round function which perfroms the rounding 
# in traditional mathematical sens
print(round(bmi)) #31
print(round(bmi, 2)) #30.85 rounds to floating point numebr
#wokrig with currentcy or money uts useful 

# assignment operator 
# accumulate the results of our calcualtions 
score = 0
 # user scores a point 
score += 1 # rather than score = score + 1
print(score) # -= *= /=
#handy when you want ot manipualte a value based inon its previosu value


#F strings 
# makes it easy to mix strings and different data types

print("your score is: " + str(score)) # this is quite painful 
# need conevnient way of incorpotating things that have different data tpes

score = 0
height = 1.8 
is_winning = True # int, float, bool

# we want to mix it all in into a sentence that is a string 
# we use something called an f string
# infront of a string (double quoes) we type chr f
# you can start adding various values into the string
print(f"Your score is = {score}, your height is {height}, you are winning  is {is_winning} ") 
# all these different data types got combined in to a strign suing an f infront of the string. 
# use curly braces to place our variables into the string