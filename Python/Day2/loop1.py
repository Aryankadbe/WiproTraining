# for i in range(11,1,-1):#range(start,end,increment)
#     print(i) #1,3,5,7,9

# for i in range(1,11):
#     print(i*2)

# mylist = ['ashish',33,45,100,3.14]

# for i in mylist:
#     print(i)

mylist =[1,2,3,4,5,6,7,8,9,10]
even =0
odd = 0
for i in mylist:
    if i%2 ==0:
        even+=1
    else:
        odd+=1

print('Even=',even)
print('odd=',odd)