# import re # re module for performing all the regular expression operations
# count=0 # to count the number of matching found
# pattern = re.compile("function")# string cob=nverts into bytecode

# matcher = pattern.finditer("A function in python is defined by a def statement. python The general syntax looks like this: def function-name(Parameter list): statements, i.e. the function body. The parameter python list consists of none or more parameters.")

# for i in matcher:
#     count+=1
#     print(i.start(),"...",i.end(),"...",i.group())
# print("Total number of matching found:",count)

# import re
# count=0
# matcher = re.finditer("Hi","HiHiHiHiHi")
# for i in matcher:# loop 4 times execute Hi
#     count+=1
#     print(i.start(),"...",i.end(),"...",i.group())
# print("Total number of matching found:",count)

# import re
# obj = input("Enter any character")#7
# objmatch=re.finditer(obj,"a7b @k9z")

# for match in objmatch:
#     print(match.start(),"....",match.end(),"....",match.group())

# import re
# a = input("enter string to perform match operation :")
# mtch = re.match(a,"python is very important language")
# print(mtch)
# if mtch!=None:
#     print("match found at begining level")
#     print(mtch.start()," ",mtch.end())
# else:
#     print("there is no matching at begining level")

# import re
# a=input("enter string to perform match iperation")
# mtch = re.fullmatch(a,"pythonisvery")
# print(mtch)
# if mtch!=None:
#     print("match found")
#     print(mtch.start()," ",mtch.end())
# else:
#     print("there is no matching at begininh level")

# import re
# a=input("enter string to perform match iperation")
# mtch = re.search(a,"python sss dynamic lannn")
# print(mtch)
# if mtch!=None:
#     print("match found")
#     print(mtch.start()," ",mtch.end()," ",mtch.group())
# else:
#     print("there is no matching anywhere")

#findall() function
# import re
# mtch= re.findall('[^a-zA-Z0-9]',"abch3hdh5bk7ZQ$&*")
# print(mtch)

# ## sub() function   3245 XXXX XXXX XXXX
# import re
# obj = re.sub('[a-zA-Z]','X','2345 ABCD Fabc deff')
# print(obj)

# import re
# obj = re.subn('[0-7]','@','ab3gd6nk17')
# print(obj)
# print("the string is=",obj[0])
# print("the number of replacement is=",obj[1]) 

#===========================================================
#WAP to check the valid mobile number

# import re
# mo = input("Enter mobile number")
# obj = re.fullmatch("[0-5]\d{9}",mo)# (0,1,2,3,4,5,6,7,8,9)
# if obj!=None:
#     print("valid mobile number")
# else:
#     print("invalid mobile number")

#=============================================================
#gmail is valid or not

# import re
# s = input("Enter Mail id:")
# m=re.fullmatch("\w[a-zA-Z0-9_.]*@gmail[.]com",s)
# if m!=None:
#     print("Valid Mail Id")
# else:
#     print("Invalid Mail Id")