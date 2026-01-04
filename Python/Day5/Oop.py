# class Student:
#     name ="Aryan" #data member

#     def info(self): #member function   , self is eqiual to this operator
#         print("Hi I am a Student")

# obj = Student() #object creation
# obj.info() #calling member function using object
# print(obj.name)

# class NewClass:
#     def __init__(self): # constructor declaration (Called Automatically)
#         print("constructor always execute first")
#     def show(self):
#         print("Welcome to class level programming")

# obj = NewClass() #creating object
# # print(obj)
# obj.show()
# obj1 = NewClass()

# class Hod:
#     def __init__(self):
#         self.name = 'Aryan Kadbe'
#         self.age = 53
#         self.empid = 1001

#     def info(self): #instance method
#         print("My name is :", self.name)
#         print("My age is:", self.age)
#         print("My emp id:", self.empid)

# obj = Hod()
# obj.info()

# class Hod:
#     def __init__(self, name , age , rollno): #parametized constructor
#         self.name = name
#         self.age = age
#         self.rollno = rollno

#     def info(self): #instance method
#         print("My name is :", self.name)
#         print("My age is:", self.age)
#         print("My rollno :", self.rollno)

# obj = Hod('Aryan', 22,10011)
# obj.info()

# class Student:
#     def __init__(self, name, rollno, mob):
#         self.name= name    # instance variable
#         self.rollno= rollno
#         self.mob = mob
 
#     def display(self): # instance method
#         print(self.name," ",self.rollno, " ",self.mob)
 
# stud = Student("prashant", 1001, 6464646464)
# stud.display()

class Student:
    #by using class name we can access static method
    @staticmethod  #decorator
    def get_personal_detail(firstname,lastname):
        print("Your Personal detail :", firstname,lastname)

    @staticmethod
    def contact_detail(mobile_no,rollno):
        print("Your Contact detail:", mobile_no, rollno)

Student.get_personal_detail("Aryan","Kadbe")
Student.contact_detail(9876543210,10011)