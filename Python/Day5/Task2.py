def count_special_cha_spaces(m):
    count =0
    for ch in m:
        if ch.isspace() or not ch.isalnum():
            count+=1
    return count

m = input("Enter charchters:").strip()
print("Number of special characters and spaces:", count_special_cha_spaces(m))