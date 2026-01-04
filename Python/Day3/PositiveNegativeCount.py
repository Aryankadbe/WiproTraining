arr=[3, -2, 7, -1, 0, 5, -4]
pos=0
neg=0
for i in arr:
    if i>=0:
        pos+=1
    else:
        neg+=1
print("Positive count:", pos)
print("Negative count:", neg)