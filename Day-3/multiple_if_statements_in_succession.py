""" we previously looked at elif to look at multiple conditions, in this were only chekcing one conditon 
weven though we have multiple , if this first condition is true then we would bypass everyhting else, what if we are in a situaiton where you need 
to check for multiple onditons even if the previosu one is true. coming back to our roller coaster probelm.
we wan tto keep a picture if we are goign on a roller coaster ride. we want to be able to charger users extra 3 pouhds if they purchase a ticekt that includes a photo. 
this is completely indpendnt of their age and their height even if we have already detrmined their age and heihg
and detmerind their ticket price this is an extra question. do you want a phot or not and if you do we are going to add extra
3 pounds to your exisitng tickt  price. """

""" 
if/elif/else

if condition1: 
 do A
elif condition2: 
 do B
else:
 do C

 multiple if

 if condition1: 
  do A
 if condition2: 
  do B
 if condition3: 
  do C

  fo rmultiple if if conditon A is true then do A, then code will go to next case,  and check if conditon 
  2 is true if it is also true , in whcih case it will do b. if the final conditoon si also treu it is goign to do c. 
   WHEREAS for if/elif/else only one of these A B or C will be carried out. comapring th eexample on the left where we are usig
   if elif else only one of these thingd A, b, OR C will be carrie dout. but on the right hand side
   all three codntions are checked and if so happens that all three conditons are true then a, b and c will all be executed. 

"""

height = float(input("what is your height"))
bill = 0 # set the bill to the price they are going to pay 
if height > 120: 
    print("you can ride the roller coaster")
    age = int(input("what is your age"))
    if age < 12:
        bill = 5
        print("please pay £5")
    elif age <= 18: 
        bill = 7
        print("Please pay $7")
    else: 
        bill = 12
        print("Please pay £12")
    photos = input("would you like photos? Please enter Y or N") 
    if photos == "Y":
            bill = bill + 3
            print(f"Your final bill is {bill: .2f}")
            #add 3 pounds to bill - create a variable called bill 
        
else: 
    print("you cannot ride the roller coaster")


    """indentation for photos is important so that it is part of the ifs if its too insdie then after the conditon is met if wont be used. """