def count_substring(String,Substring):
    count=0
    sub_len=len(Substring)

    for i in range(len(String)-sub_len+1):
        if String[i:i+sub_len]==Substring:
            count+=1

    return count

string=input("Enter the main string:")
substring=input("Enter the substring to be counted:")
print("The count of substring is:",count_substring(string,substring))
