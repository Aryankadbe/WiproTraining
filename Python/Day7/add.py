import sys

# print("Script Name: ", sys.argv[0]) #argv is like a list
# argv[0] index is reserved for the add.py name
# print("Arguments passed: ",sys.argv[1:])
# print(sys.argv)

# a = int(sys.argv[1])
# b = int(sys.argv[2])

# print("Sum:", a+b)


# if len(sys.argv)!=3:
#     print("Usage: python add.py num1 num2")
# else:
#     a = int(sys.argv[1])
#     b = int(sys.argv[2])
#     print("Sum:", a+b)


# operation = sys.argv[1]
# a = int(sys.argv[2])
# b = int(sys.argv[3])

# if operation == "add":
#     print(a+b)
# elif operation == "sub":
#     print(a-b)
# elif operation == "mul":
#     print(a*b)
# elif operation == "div":
#     print(a/b)
# else:
#     print("Invalid operation")

#-------------------------------------------------------------
#Generator

# def myname(): # called function
#     yield 'a'
#     yield 'r'
#     yield 'y'
#     yield 'a'
#     yield 'n'
# output = myname() #calling function
# print(next(output))
# print(next(output))
# print(next(output))
# print(next(output))
# print(next(output))


# square = lambda x : x*x
# print(square(5))
# if we have to pass funtion as a argument we use lambda function

# numbers = [1,2,3,4,5]
# squares = list(map(lambda x: x*x,numbers))
# print(squares)

# names = ["python","ai","ml"]
# result = list(map(lambda x: x.upper(),names))
# print(result)

# numbers =[1,2,3,4,5,6]
# evens = list(filter(lambda x: x%2 ==0,numbers))
# print(evens)

# names=["Python","Ml","Data","Science"]
# result = list(filter(lambda x: len(x)>4,names))
# print(result)

# from functools import reduce
# numbers = [1,2,3,4,5]
# total =reduce(lambda x, y:x+y,numbers)
# print(total)

# from functools import reduce
# numbers = [10, 45, 3, 99, 23]
# maximum = reduce(lambda x, y: x if x > y else y, numbers)
# print(maximum)

#Combined Example (map + filter + reduce)
 
from functools import reduce
numbers = [1, 2, 3, 4, 5, 6]
result = reduce(
    lambda x, y: x + y,
    map(lambda x: x * x, filter(lambda x: x % 2 == 0, numbers))
)
print(result)