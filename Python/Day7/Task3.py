def common(a1,a2,a3):
    result = list(set(a1) & set(a2) & set(a3))
    return result

a1=list(map(int,input("Enter first array:").split()))
a2=list(map(int,input("Enter second array:").split()))
a3=list(map(int,input("Enter third array:").split()))

print("Common:",common(a1,a2,a3))