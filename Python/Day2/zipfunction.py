#zip() function we can take multiple range function

# for i, j in zip(range(1,6), range(5,0,-1)):
#     if i==3 and j==3:
#         continue
#     print(i,' ',j)

# list = [1,2,3,4,5,6,7,8,9,10]
# sum=0
# for x in list:
#     sum+=x
# print("The Sum=",sum)

# name = "prashant"
# newname =''
# for i in name:
#     if i in name:
#         if i not in newname:
#             newname=newname+i
# print(name)
# print(newname)

# name ="prashant"
# i=0
# for x in name:
#     if x =='n':
#         print("The character present at index number",i,"value=",x)
#         break
#     i=i+1

#zip() function we can take multiple range function

for i, j in zip(range(1,6), range(5,0,-1)):
    if i==3 and j==3:
        continue
    print(i,' ',j)