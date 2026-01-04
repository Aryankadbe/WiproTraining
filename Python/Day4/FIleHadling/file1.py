# f = open("sample.txt", "w")
# print("name of file:", f.name)
# print("file mode   :", f.mode)
# print("readable    :", f.readable())
# print("writable    :", f.writable())
# print("file closed :", f.closed)
# f.close()
# print("file closed after closing:", f.closed)


## performing write operation

# f = open("sample.txt", "w")
# f.write("\n Nagpur is a smart city")
# f.close()
# print("file operation is done")

## inserting list
# f= open("sample.txt", "w")
# mylist=["aryan " , "kadbe ","Nagpur"]
# f.writelines(mylist)
# f.close()
# print("Written work is done")

# reading data from a file
# f=open("sample.txt","r")
# print(f.read())
# f.close()

## performing append operation
# f = open("sample.txt","a")
# f.write("\n Welcome to Orange City")
# f.write("\n I live in this city and it is very beautiful")
# f.close()
# print("Append operation is done")

with open("sample.txt","w") as f:
    f.write("amit\n")
    f.write("ashish\n")
    f.write("Prashant\n")
    print("file closed:",f.closed)
print("File closed:",f.closed)