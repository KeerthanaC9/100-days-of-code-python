import random

friends = ["alice", "bob", "charlie", "david", "Emmanuel"]

#1 option
print(random.choice(friends))

#2 option
random_name = random.randint(0, 4)
print(friends[random_name])
