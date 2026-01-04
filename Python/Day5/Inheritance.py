# #Single level Inheritance
# class College: #parent class
#     def college_name(self): #member function of college
#         print("Modern College")

# class Student(College): #child class
#     def student_info(Self): #member function of student
#         print("Name : Aryan Kadbe")
#         print("Branch: AIML")

# obj = Student()#object creation of child class
# obj.college_name() #calling parent class member function using child class object
# obj.student_info() #calling child class member function using child class object
#==============================================================================================
# #Multi level Inheritance
# class College:
#     def college_name(self):
#         print("Modern College")

# class Student(College):
#     def student_info(self):
#         print("Name : Aryan Kadbe")
#         print("Branch: AIML")

# class Exam(Student):
#     def subject(self):
#         print("Subject1: System Design")
#         print("Subject2: Math")
#         print("Subject3: Machine Learning")

# obj = Exam()
# obj.college_name()
# obj.student_info()  
# obj.subject()

# =====================================================================================================

# Multiple Inheritance

# class SubjMarks: #class-1
#     math = int(input("Enter paper marks of math:"))
#     DE = int(input("Enter paper marks of Design Engineering:"))
#     c = int(input("Enter paper marks of C Programming:"))
#     english = int(input("Enter paper marks of English:"))

# #====================================parent class-1
# class PractMarks: #parent class-2
#     cpract = int(input("Enter practicals marks of C Programming:"))
# #========================================
# # child class
# class Result(SubjMarks,PractMarks):
#     #print if student pass in both subject and practical 

#     def total(self):
#         if self.math>=40 and self.DE>=40 and self.c>=40 and self.english>=40 and self.cpract>=40:
#             print("Pass")
#         else:
#             print("Fail")

# obj = Result()
# obj.total()
 
