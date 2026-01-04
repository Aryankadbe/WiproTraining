# Writing data to csv file
# import csv
# with open("emp.csv","w",newline='') as f:
#     w = csv.writer(f) # return csv writer object
#     w.writerow(["ENO","ENAME","ESAL","EADDR"])
#     n=int(input("Enter Number of Employees:"))
#     for i in range(n):
#         eno=input("Enter Employee No:")
#         ename=input("Enter Employee Name:")
#         esal=input("Enter Employee Salary:")
#         eaddr=input("Enter Employee Address:")
#         w.writerow([eno,ename,esal,eaddr])
# print("Total Employees data written to csv file successfully")

#=========================================================================

#Reading Data from csv file:
# import csv
# f=open("student.csv",'r')
# r=csv.reader(f) #returns csv reader object
# data=list(r)
# #print(data)
# for line in data:#0
#     for word in line:
#         print(word,"\t",end='')
#     print()

 #===================================================================== 
# 1. rstrip()===>TO remove spaces at right hand side
# 2. lstrip()===>To remove spaces at left hand side
# 3. strip()===>To remove spaces both sides 

# programming=input("ENter your programming Name:")
# p_name = programming.rstrip()
# if p_name=='Python':
#     print(p_name)
# elif p_name=='Java':
#     print(p_name)
# elif p_name=='Cpp':
#     print(p_name)
# else:
#     print("Wrong programming name") 

#----------------------------------------------------------------

# s=[i*i for i in range(1,11)]#10
# print(s)
# #[1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

# # val=[2**i for i in range(1,6)]#5
# # print(val)
# # [2, 4, 8, 16, 32]

# val2 =[i for i in s if i%2==0 ]
# print(val2)

#-----------------------------------------------------------------

# v=['a','e','i','o','u']
# w=input("Enter the word where we will search the vowels: ")
# # w = prashantjha
# found=[]#a
# for i in w:#i=5:a
#     if i in v:
#         if i not in found:
#             found.append(i)
# print('Found vowels',found)
# print('Unique vowels',len(found),'from the given word: ',w)

#-----------------------------------------------------------------

# WAP to take dictionary from the keyboard and print the sum of values

# d = eval(input("Enter dictinary:"))
# s =sum(d.values())
# print("Sum=",s)

#--------------------------------------------------------------------

#Write a program to accept student name and marks from the keyboard
# and creates a dictionary. Also display student marks by taking student name
# as input?

# n=int(input("Enter the number of Students: "))
# d={}
# for i in range(n):
#     name = input("Enter Student Name: ")
#     marks=input("Enter Student Marks: ")
#     d[name]=marks # name is key , marks i value
# while True:
#     name = input("Enter Student Name to get Marks: ")
#     marks= d.get(name,-1)#If a key does not exist, using [] causes an error, but get() does not.
#     if marks==-1:
#         print("Student Not Found")
#     else:
#         print("The Marks of",name,"are",marks)
#     option = input("Do you want to find another student marks[Yes|No]")
#     if option =="No":
#         break
# print("Thanks for using our application")

#-------------------------------------------------------------------
# Dictionar Comprehension:

# squares = {x:x*x for x in range(1,6)}
# print(squares)

# doubles = {x:2*x for x in range(1,6)}
# print(doubles)
#-----------------------------------------------------------------------

# How to read multiple values from the keyboard in a single line:

# a,b=[int(x) for x in input("Enter 2 numbers:").split()]
# print("Product is: ",a*b)

#-----------------------------------------------------------------------

#Write a program to read 3 float numbers from the keyboard with
#separator and print their sum

# a,b,c = [float(x) for x in input("Enter 3 float numbers: ").split(',')]
# print("The sum is:",a+b+c) # Enter the values in , form 

#-------------------------------------------------------------------------

# Replacing a string with another string:
# s.replace(oldstring,newstring)
#inside s,every occurrence of oldstring will be replaced with newstring

s=""
s1=s.replace("difficult","easy")
print(s1)
# All occurrences will be replaced
s="ababababababab"
s1=s.replace("a","b")
print(s1)
