# #polymorphism 
# class Principal:
#     def role(self):
#         print("I am managong all activity of college")

# class Dean:
#     def role(self):
#         print("Dean = I am decision taking person")

# class Hod:
#     def role(self):
#         print("Hod = I have resposibility of Teacher and Students")

# class Faculty:
#     def role(Self):
#         print("Faculty = I have to complete syllabus successfully")

# #=======Class Declaration completed=======================================

# def func(obj): #called func obj= 1:Dean
#     obj.role() # calling function
# campus=[Principal(), Dean(), Hod(), Faculty()]
# for obj in campus: #obj = [0:Principal(),1:Dean()]
#     func(obj)        
# #======================================================================
# in python Method Overloading is not possible
# if we are trying to declare multiple methods wuth same name and 
# different number of arguments then python will always consider the last method

# class Arithmatic:
#     def add(self,a):
#         print(a)
#     def add(self,a,b):
#         print(a+b)
#     def add(self,a,b,c):
#         print(a+b+c)

# obj = Arithmatic()
# # obj.add(10)
# # obj.add(10,20)
# obj.add(1,2,3)      

# to handle overloaded method in Python
# if method with variable number of arguments required then we can
# habdle with default arguments

# class Arithemetic:
#     def add(self,a=None,b=None,c=None):
#         if a!=None and b!=None:
#             print(a+b)
#         elif a!=None and b!=None and c!=None:
#             print(a+b+c)
#         else:
#             print("Enter atleast two arguments")

# obj = Arithemetic()
# obj.add(10)
# obj.add(10,20)
# obj.add(1,2,3)

# #==========================================================
# constructor overloading is not possible in python
# If we define multiple constructors in a class then python will consider only last constructor

# class Arithmetic:
#     def __init__(self):
#         print("There is no argument:")
#     def __init__(self,a):
#         print("One argument:")
#     def __init__(self,a,b):
#         print("Two argument:")

# # obj = Arithmetic()
# # obj = Arithmetic(10)
# obj = Arithmetic(10,20)
# #==========================================================

# class Deposit:
#     def __init__(self,cash):
#         self.cash = cash

# d1 = Deposit(1000) #d1 will create separate memory
# d2 = Deposit(2000) #d2 will create separate memory
# print(d1+d2)

#===============Method Overloading===========================

# class Rbi:
#     def homeLoan_ROI(self):
#         print("Home Loan Rate of Interest is 7.5%")

#     def carLoan(self):
#         print("Car Loan Rate of Interest is 8%")
    
# class Sbi(Rbi):
#     def homeLoan_ROI(self):
#         print("Home Loan Rate of Interest is 6.5%")
#         super().homeLoan_ROI() #super method is used to call parent class method

# obj = Sbi()
# obj.homeLoan_ROI()
# obj.carLoan()

# constructor overloading 

class Father:
    def __init__(self):
        print("Father: I am already at breakfast table")

class Child(Father):
    def __init__(self):
        print("Child: I will be late for breakfast")
        super().__init__()

obj = Child()