import re
 
a= input("Enter pattern: ")
 
with open("sample.txt", "r") as f:
    text = f.read()
 
for m in re.finditer(a,text):
    print(m.start(), m.end(), m.group())