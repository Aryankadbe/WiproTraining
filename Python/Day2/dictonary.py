# mydict ={
#     101 : "prashant",
#     102 : "ashish",
#     "103" : "mohit",
#     "104" :"trivane",
#     101 : "ashish",
#     104 : "ashish"


# }
# print(mydict)

# mydict[102]= "peter"
# print(mydict)

# for x in mydict: #print keys
#     print(x)

# for x in mydict.values(): #prints values
#     print(x)

# for x,y in mydict.items(): #prints key and values
#     print(x,y)

# mydict["mobile_no"]= 123456584 #adding new key value pair
# print(mydict)

mydict = {
    101:"Aryan",
    "Profession":"Senior Connsultant",
    "Company":"Infosys",
    "emp_id":1001
}
# mydict.pop("Company") #removes key value pair
# print(mydict)

newdict = mydict.copy() #copying dictionary
print(newdict)

