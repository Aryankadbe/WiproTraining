#==================================
# find function
# s = "Help4code is a best platform for practicing programming"
# print(s.find("Help4code"))
# print(s.find("python"))
# print(s.find("programming"))
#==========================================
# joins function
# s = "Aryan", "Rahul" , "Saroj" , "Mahesh"
# m = '|'.join(s)
# print(m)
#=================================================
#Functions

# s = "Python is a High level programming Language"
# print(s.lower())
# print(s.upper())
# print(s.swapcase())
# print(s.title())
# print(s.capitalize())
#=======================================
#Formatting

print('Subject Marks :')
phy = 50
chem = 60
maths =70
print("Physics = {} Chemistry = {} Math = {}".format(phy,chem,maths))
print("Physics = {0} Chemistry = {1} Math = {2}".format(phy,chem,maths))
print("Physics = {x} Chemistry = {y} Math = {z}".format(x=phy,y=chem,z=maths))
total = phy + chem+ maths
print("Toatal Marks",f"{total}")
print("Roll No","7".zfill(4))