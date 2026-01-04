list = [1, 2, 2, 3, 4, 3, 5]
dict = {}
for i in list:
    count = 0
    for j in list:
        if i == j:
            count +=1
            dict[str(i)] = count
print(dict)