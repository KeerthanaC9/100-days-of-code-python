import random

import my_module

random_integer = random.randint(1, 10)
print(random_integer)
print(my_module.my_favorite_number)

"""when you have large amound of code, it is good to organise them into modules in which each moduel has different functionlities towards a bigger program. 
for instance one person cannot be developing a car, one person may work on the tyre module, another on the enginer module. therefore it makes it easy to 
collobroate and work on large pieces of code. adn you can call them through import. """

"""the random.ranint(a, b) this bascially returns a random integre wwithin the random so greater than equal to a or less than and equal to b"""