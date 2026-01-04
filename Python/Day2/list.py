# mylist = ["Aryan","Kadbe","Rahul", 23,27.00,"Saroj","Dr Mahesh"]

# print(mylist)
# #mylist[2]="Yash" #TO change the list element

# # mylist.append('harsh')
# # mylist.append('laxman') #append() used to add the element in the last of the list
# #============insert, remove , copy Method=======
# mylist.insert(1,"Tanisha")
# mylist.remove("Tanisha")

# newlist=mylist.copy()
#=====MultiDimentional List=======
# 

# list1=["Aryan","Kadbe"]
# #print(list1*2)  #it will print two times

# list2=[50,25,.50,'Boss']
# #del list2[2]
# #print(list1+list2)
# list2.clear()
# print(list2)

# name=("Aryan") #str
# print(name)
# myname = list(name) #typecasting through constructor
# print(myname)

# mylist =[40,30,20,10]
# mylist.reverse()
# print(mylist)
#==================================================================
# sorting Method

# mylist =[44,22,77,0,9,88] #0,9,22,44,77,88
# #mylist.sort()
# mylist.sort(reverse=true) #first it willl sort in ASC then the sorted will be in DESC
# print(mylist)

# default sort order for number is ascending order
#default sort order for string is aplhabetical order
# we should know that the list should contain homogenious
# data otherwise we will get typeerror
# python 2 first sort number then string follow
#================================================================

# ALising *********************** means assigning one variable reference to another

mylist=[44,22,77,0,9,88]
newlist = mylist
print(id(mylist))
print(id(newlist))