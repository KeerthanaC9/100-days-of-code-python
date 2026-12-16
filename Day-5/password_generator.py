import random
# build a password generator 
letters = ['a', 'b', 'c', 'd']
numbers = ['0', '1', '2', '3']
symbols = ['!', '#', '$', '%']

print("welcome to the PyPassword Generator!")
number_of_letter = int(input("How many letters would you like in your password?\n"))
number_of_symbols = int(input("How many symbols would you like?\n"))
number_of_numbers = int(input("How many numbers would you like in your password"))

password = ""
for char in range(1, number_of_letter + 1):
    password += random.choice(letters)

for char in range(1, number_of_symbols + 1):
    password += random.choice(symbols)

for char in range(1, number_of_numbers + 1):
    password += random.choice(numbers)

print(password)



#print(f"your password is: ")
