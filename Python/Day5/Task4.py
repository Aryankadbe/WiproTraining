def min_key_value(d):
    min_key= None
    min_value = float('inf')

    for key,value in d.items():
        if value< min_value:
            min_value = value
            min_key = key
    return min_key

d = {"X":20,"Y":10,"Z":30,"A":5}
print("Key with minimum value:", min_key_value(d))