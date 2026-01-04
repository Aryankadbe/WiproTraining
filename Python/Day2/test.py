# arr= [1,2,3,4,5,6]
# for i in range(1,6):
#     arr[i-1] = arr[i]
# for i in range(0,6):
#     print(arr[i], end=" ")

# mycart = [10,20,800,60,700]
# for i in mycart:
#     if i>400:
#         print("This is not in my Buget")
#         break
#     print(i)

# mycart = [10,20,800,60,700]
# for i in mycart:
#     if i>400:
#         print("This is not in my Buget")
#         continue
#     print(i)

# for i in range(1,5):
#     if i ==3:
#         break
#     print(i)

# for i in range(1,5):
#     if i ==3:
#         continue
#     print(i)

for i in range(1,6):
    if i==3:
        continue
    print(i,6-i)