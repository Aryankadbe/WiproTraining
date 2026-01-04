ch = ord(input("Enter any character: "))
#ord function used to convert in ASCII code
if ch>=65 and ch<=91: #A =65
    print("Your entered character is an Uppercase letter")
elif ch>=97 and ch<=122: #a=97
    print("Your entered character is a Lowercase letter")
elif ch>=48 and ch<=57: #0=48
    print("Your entered character is a Digit")  
else:
    print("Your entered character is a Special character")