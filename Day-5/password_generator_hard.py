import random
# build a password generator 
letters = ['a', 'b', 'c', 'd']
numbers = ['0', '1', '2', '3']
symbols = ['!', '#', '$', '%']

print("welcome to the PyPassword Generator!")
number_of_letter = int(input("How many letters would you like in your password?\n"))
number_of_symbols = int(input("How many symbols would you like?\n"))
number_of_numbers = int(input("How many numbers would you like in your password"))

password_list = []
for char in range(1, number_of_letter + 1):
    password_list.append(random.choice(letters))

for char in range(1, number_of_symbols + 1):
    password_list.append(random.choice(symbols))

for char in range(1, number_of_numbers + 1):
    password_list.append(random.choice(numbers))

print(password_list)
# how can we mess up the order of our list 
random.shuffle(password_list)
print(password_list)

# turn it back into a string 
password = "" # password variable which is going to start of as an empty string and we are going to add the random character into it 
for char in password_list: 
    password += char
print(f"your password is: {password}")
