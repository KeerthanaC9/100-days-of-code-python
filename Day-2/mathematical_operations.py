print(7-3)
print(3*2)
print(6 / 3)
# even though 6 divides cleanly into 3 we get a float 2.0
# we might not want that so ther is another python operator 
print(6 // 3) # two forward slashes
print(type(6 // 3)) # this confirms that its coming out as an integrer
# rather than a flaot
# but be careful with this because what it is doin gis doign the first step 
# adn then sinmply removing all of the decimal places. 

print( 5 / 3)
print (5 // 3) #it becomes 1 which is incorrect it wipes of rest of numebrs
#in integr conversion

print(2**2)  # this is 2 to the power of 2
print(2**3)

#need to be careful when you have more than one operatinon in the am eline

#pedmas = PRioirty is paraenteses, exponents, multiplication, 
#division and addition 
#()
#**
#* OR /
#+ OR -

#multiplication and division are same but the calcuition ot the msot left will be priotiesed

print(3 * 3 / 3 - 3) # 0.0

# challenge 

height = float(input("Please enter your height in metres: "))
weight = float(input("Please enter your weight in kilograms: "))

bmi = weight / (height ** 2)

print("Your BMI is:", bmi)

# the type of data comes before the input please keep this in mind