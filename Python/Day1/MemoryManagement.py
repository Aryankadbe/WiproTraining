# math = 50
# chem = 50 
# # phy = 50
# # english = 60
# # print(id(math))
# # print(id(chem))
# # print(id(phy))
# # print(id(english))
#============================================
# x=10
# y=10
# print(id(x))
# print(id(y))
# print(x is y)
# print(x is not y)
#================================
# # Membership Operator
# name = "AryanKadbe"
# print('A' in name) # True
# print('z' in name) # False
# print('z' not in name) #True
# print('2' in name)# False
#========================================
phy = int(input("Enter Physics marks: "))
math = int(input("Enter Maths marks: "))
chem = int(input("Enter Chemistry marks: "))

if phy>=40 and math>=40 and chem>=40:
    print("Pass")
else:
    print("Fail")

