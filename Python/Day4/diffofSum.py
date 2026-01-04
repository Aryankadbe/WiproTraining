def diffofSum(m,n):
    divisibleSum=0
    notDivisibleSum=0

    for i in range(1,n+1):
        if(i%m==0):
            divisibleSum+=i
        else:
            notDivisibleSum+=i
    
    return notDivisibleSum-divisibleSum

m=int(input("Enter the value of m: "))
n=int(input("Enter the value of n: "))
result=diffofSum(m,n)
print("The difference between the sum of non-divisible and divisible numbers is:",result)