# An abstract class can be considered as a blueprint for other classes.
# It allows you to create a set of methods that must be created within
# any child classes built from the abstract class.
# A class which contains one or more abstract methods is called an abstract class.
# An abstract method is a method that has a declaration but does not have an
# implementation.
 
#  While we are designing large functional units we use an abstract class.
# When we want to provide a common interface for different implementations of a component,
# we use an abstract class

# Why use Abstract Base Classes :
# By defining an abstract base class,
# you can define a common Application Program Interface(API) for a set of subclasses.
# This capability is especially useful in situations where a third-party is going to provide implementations,
# such as with plugins, but can also help you when working in a large
# team or with a large code-base where keeping all classes in your mind
# is difficult or not possible.

# from abc import ABC, abstractmethod #importing abstract base class mo0dule Abstract Base Class
# class Help4code(ABC): #abstract class
#     @abstractmethod #decorator to declare abstract method
#     def training(self): #abstract method
#         pass

#     @abstractmethod
#     def placement(self): #abstract method
#         pass

# class Aryan(Help4code):
#     def training(self):
#         print('C,c++,Java')
#     def placement(self):
#         print("Java Placement")

# class Prashant(Help4code):
#     def training(self):
#         print("Python | Django")
#     def placement(self):
#         print("Python Placement Students")

# class Ashish(Help4code):
#     def training(self):
#         print("Machine Leanring")
#     def placement(self):
#         print("Data Science Placement ")

# obj1 = Aryan()
# obj1.training() #calling concrete method
# obj1.placement()

# obj2 = Prashant()
# obj2.training()
# obj2.placement()

from abc import ABC, abstractmethod
class Irctc(ABC): #abstract class

    @abstractmethod
    def bookTicket(self): #abstract method
        pass

class MakeMyTrip(Irctc):
    def bookTicket(self):
        print( " =====================================")
        print("    Welcome to makemytrip.com  ")
        source      = input("Enter a Source Station Name:")
        destination = input("Enter a Destination Name:")
        date        = input("Enter Journey Date:")
        print( " =====================================")

class GoIbibo(Irctc):
    def bookTicket(self):
        print("    Welcome to GoIbibo.com  ")
        source      = input("Enter a Source Station Name:")
        destination = input("Enter a Destination Name:")
        date        = input("Enter Journey Date:")

class Yatra(Irctc):
    def bookTicket(self):
        print("    Welcome to Yatra.com  ")
        source      = input("Enter a Source Station Name:")
        destination = input("Enter a Destination Name:")
        date        = input("Enter Journey Date:")
        

m = MakeMyTrip()
m.bookTicket()
g = GoIbibo()
g.bookTicket()
y = Yatra()
y.bookTicket()