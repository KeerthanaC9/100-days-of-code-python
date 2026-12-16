Conditional Statements, Logical Operators, Code Blocks and Scope
1. The basic Python decision-making structure
This is the structure I recommend learning first:


python
if condition:
    # Do something
elif another_condition:
    # Do something different
else:
    # Do something if none of the above are true
Think of it like asking a series of questions.

if = Is this condition true?

elif = If not, is this other condition true?

else = If none of those conditions are true, do this.

Example

python
age = int(input("How old are you? "))

if age < 12:
    print("You are a child")
elif age < 18:
    print("You are a teenager")
else:
    print("You are an adult")
Notice:

You start with if.

You can have as many elif statements as you need.

You can have one else at the end.

You don't need an else if you don't need one.

2. Understanding indentation
This is probably the most important part.

Python uses indentation to understand which instructions belong together.

Look at this example:

Example:


python

if age >= 18:
    print("You are an adult")
    print("You can vote")

print("Thank you for using the program")
  
Indented
Both print statements belong to the if condition.

Not indented
This print statement runs regardless of the condition.

A useful rule:

Same indentation = same level of instruction.

More indentation = instruction belongs inside something else.

Less indentation = you're moving back out of that section.

3. Understanding nested if statements
This is where things get a little more interesting.

You can put an if statement inside another if statement.

For example, your roller coaster program:


python
if height > 120:
    print("You can ride")

    age = int(input("What is your age? "))

    if age < 12:
        bill = 5
    elif age <= 18:
        bill = 7
    else:
        bill = 12

else:
    print("You cannot ride")
Think about it logically:

Is height greater than 120cm?

YES
Check age

Work out the ticket price

NO
Cannot ride

Print the message

Notice that the age conditions are indented further because they only apply if the height condition is true.

4. A structure you can follow for most beginner programs
I would recommend using this general template when starting a new project:


python
# 1. Welcome message
print("Welcome to the program")

# 2. Collect information
name = input("What is your name? ")
age = int(input("How old are you? "))

# 3. Set starting variables
bill = 0

# 4. Make decisions
if age < 12:
    bill = 5
elif age <= 18:
    bill = 7
else:
    bill = 12

# 5. Perform calculations
final_bill = bill

# 6. Display the result
print(f"Your bill is £{final_bill:.2f}")