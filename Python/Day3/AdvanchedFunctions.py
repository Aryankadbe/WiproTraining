# nested function
# def outerFunction():
#     def innerFunction():
#         print("Inner block of function")
#     innerFunction()
#     print("Outer block of function")
# outerFunction()

#Anonymous function/Lambda function:  It is mostly used for one time purpose
#For quick tasks

# s= lambda n:n*n
# print("The square of 4 is:",s(4))
# print("The square of 5 is:",s(5))

val = lambda a,b:a-b
print("The Subtraction of 100,50 is:",val(100,50))

x = lambda a: a+10
print(x(5))

x = lambda a,b:a*b
print(x(5,6))

x = lambda x,y,z : x+y+z
print(x(5,6,2))

