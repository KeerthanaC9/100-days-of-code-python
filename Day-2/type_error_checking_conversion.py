print(type("Hello"))
#vhrcks this peiece of data and tells us this is a string

print(int("123") +int("456")) # both are string types
#cant do the same with "abc" letters, be careful doing type conversions

int()
float()
str()
bool()

# to convert
name_of_the_user = input("enter your name")
length_of_name = len(name_of_the_user)

#cannot concatonae string and integer

print(type("Number of letters in your name: ")) #str
print(type(length_of_name)) #int

print("Number of letters in your name: " + str(length_of_name))

# one is string and one is int
# in order to concatonate both data types must be the same