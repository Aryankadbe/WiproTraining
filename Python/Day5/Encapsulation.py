# class Base:#parent class
#     def __init__(self):
#         print("Parent class constructor called")
#         self.a = "prashant" #public data member
#         self.__c="Ashish" #private data member

# #Creating a derived class/child class
# class Derived(Base): #child class
#     def __init__(self):
#         # Calling constructor of Base class
#         Base.__init__(self) #calling parent class constructor
#         print("Calling private member of base class: ")
#         print(self.a)
#         print(self.__c)
# obj1=Derived()
# # print(obj1.a)
# # print(obj1.__c)
# obj2= Base()
# print(obj2.__c)

class Rbi:

    #internally we have default consurctor
    #Declaring public method
    def publicPolicy(self):
        print("Check the public policy of RBI")

    # Declaring private method
    def __privatePolicy(self):
        print("There is some private policy which is not accessible for public")

class Sbi(Rbi): 
    def __init__(self): # first sbi class constructor called
        Rbi.__init__(self) # second parent class constructor called

    def callingPublicMethod(self): #child class public method
        print("\nInside child class")
        self.publicPolicy() #calling parent class public method

    def callingPrivateMethod(self): #child class public method
        self.__privatePolicy() #calling parent class private method

# obj1 = Sbi()
# obj1.callingPublicMethod()
# obj1.callingPrivateMethod() # attribute error not able to access private method of parent class
# obj1.publicPolicy()
# obj1.__privatePolicy()
obj2= Rbi()
obj2.publicPolicy()
obj2.__privatePolicy()
#   we can access private method outside the class using name mangling
# obj2._Rbi__privatePolicy()  also by getter setter method we can access private members