print("Welcome to the tip calculator!")

bill = float(input("what was the total bill? £"))

# bill is going to have data type str
tip = int(input("what percentage tip would you like to give? : 10, 12 or 15"))

people = int(input("How many people are splitting the bill?"))

# we now have all the data collected from the user
# we are ready to do some maths 
# tip = multiply by 1.1 etc 

#bill_with_tip = tip / 100 * bill + bill
# another way bill_with_tip = bill *( 1 + tip / 100)
#print(bill_with_tip)

# another way is to split everything up 
tip_as_percent =  tip / 100 
total_tip_amount = bill *  tip_as_percent 
total_bill = bill + total_tip_amount

bill_per_person = total_bill / people 
# bill_per_person is a floating point number 

final_amount = (round(bill_per_person, 2))
print(f"Each person should pay: £{final_amount}")

#final_amount = round(bill_per_person, 2)
#print(f"Each person should pay: £{final_amount:.2f}")