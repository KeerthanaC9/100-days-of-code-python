weight = float(input("please enter your weight"))
height = float(input("please enter your height"))
bmi = weight / height ** 2
print(round(bmi,2))

if bmi < 18.5: 
    print("underweight")
elif bmi < 25:
    print("normal")
else: 
    print("overweight")