# # user defined function
# def login(): #called function
#     username =input("Enter username:")
#     password = input("Enter password:")
#     if username==password:
#         print("Login Successful")
#     else:
#         print("Wrong Credentials")
    
# login() #calling function

# def add():
#     val1= int(input("Enter first value:"))
#     val2= int(input("Enter second value:"))
#     a= val1+val2
#     s = val1 - val2
#     d = val1/val2
#     m = val1 * val2
#     return a, s, d, m
# result = add()
# print("Result:", result)
# print("Addition:",result[0])
# print("Subtraction:",result[1])
# print("Division:",result[2])    
# print("Multiplication:",result[3])

# def f(i,values=[]): #default list
#     values.append(i)#[1] [1, 2]  [1, 2, 3]
#     print(values)
# f(1)
# f(2)
# f(3)

# arr =[[1,2,3,4],
#       [4,5,6,7],
#         [8,9,10,11],
#           [12,13,14,15]]
# for i in range(0,4):
#     print(arr[i].pop()) #arr[0] and pop will remove last element of that list like stack

data = [[[1,2],[3,4]],[[5,6],[7,8]]]

def fun(m):
    v= m[0][0]
    for row in m:
        for element in row:
            if v<element: v= element
    return v
print(fun(data[0]))