import random

#random_integer = random.randint(1, 10)
#print(random_integer)
random_number_0_to_1 = random.random() * 10
print(random_number_0_to_1)
#random.random()  geenrates a random floating point number bettween 0.0 <= X < 1.0
# first random refers to module random and the sencod erefers to the funtciton
# you can expalnd it by multiplying by 10
# now we have shifte it to 0 and 10 0>= not including 10

random_float = random.uniform(1, 10)
print(random_float)
#random.uniform(a,b) return a random floating point numebr such that a a <= N <=b for a<=b and b<=N <= a for b< a
#greater than or equal to the lower bound and less than or equal to the upper . so includive og both