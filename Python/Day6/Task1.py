def exponential(num,exponent):
    result =1
    for i in range(exponent):
        result = result*num
    return result

number = int(input("Enter a number:"))
exp = int(input("Enter the exponent:"))
print(exponential(number,exp))