def lucky(pType,K,prices):
    count=0

    for i in range(pType):
        for j in range(i+1,pType):
            if abs(prices[i]-prices[j])==K:
                count+=1
    return count

pType=int(input("Enter number of ProductTypes:"))
K = int(input("Enter the lucky difference K:"))
prices= list(map(int,input("Enter the prices of product types:").split()))
print(lucky(pType,K,prices))
