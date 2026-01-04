#accesing by using actual model name
# First save the module file then use it here

# import module1
# module1.square(5)
# module1.welcome("Aryan","Kadbe")
# print("Value of pi is:", module1.pi)

#accessing by using short version of module name
# import module1 as mod
# mod.square(6)
# mod.welcome("Aryan","Kadbe")
# print("Value of pi is:", mod.pi)

#accessing specific fun/var/class
# from module1 import square,pi
# square(7)
# print("Value of pi is:", pi)

#import everything
# from module1 import *
# square(8)
# welcome("Aryan","Kadbe")
# print("Value of pi is:", pi)

# from math import *
# print(int(sqrt(4)))
# print(ceil(10.1))
# print(floor(10.1))
# print(fabs(-10.6)) # converts the neagtove to positive
# print(fabs(10.6)) # same

# from random import *
# for i in range(5):#0-4
#     print((random())) # rturns float value between 0.0 to 1.0


# from random import *
# for i in range(5):#0-4
#     print(randint(1,100)) # rturns int value between 1 to 100

# from random import *
# for i in range(10):
#     print(uniform(1,10)) # returns float value between 1 to 10

from random import *
list =["Aryan","John","David","Smith","Karan"]

for i in range(10):
    print(choice(list))