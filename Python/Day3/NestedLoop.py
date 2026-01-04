# 1 1 1
# 2 2 3 
# 3 3 3
# 4 4 4
# ====================

# for i in range(1,5):# for outer loop
#     for j in range(1,4): # for inner loop
#         print(i, end=" ")
#     print()
# ==============================================================
# n =int(input("ENter numver of rows: "))
# for i in range(1,n+1):
#     for J in range(1,n+1):
#         print(i, end=" ")
#     print()

#output:
# 1 1 1 1 1 
# 2 2 2 2 2
# 3 3 3 3 3
# 4 4 4 4 4
# 5 5 5 5 5

#============================================================

# n =int(input("ENter numver of rows: ")) #5
# for i in range(1,n+1):
#     for J in range(1,n+1):
#         print(chr(64+i), end=" ")
#     print()

# # #output:
# ENter numver of rows: 5
# A A A A A 
# B B B B B
# C C C C C
# D D D D D
# E E E E E

#==============================================================

# n= int(input("Enter number of rows: ")) #5
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         print(n+1-i,end=" ")
#     print()

# # output:
# Enter number of rows: 5
# 5 5 5 5 5 
# 4 4 4 4 4
# 3 3 3 3 3
# 2 2 2 2 2
# 1 1 1 1 1
# ============================================================

# n= int(input("Enter number of rows: ")) #5
# for i in range(1,n+1):
#     for j in range(i+1,n+1):
#         print("*",end=" ")
#     print()

# # # output:
# Enter number of rows: 5
# * * * * 
# * * *
# * *
# *
# ============================================================
# n= int(input("Enter number of rows: ")) #5
# for i in range(1,n+1):
#     for j in range(1,1+i):
#         print(chr(64+i),end=" ")
#     print()
# # # output:
# Enter number of rows: 5
# A 
# B B
# C C C
# D D D D
# E E E E E
# ============================================================

# n= int(input("Enter number of rows: ")) #5
# for i in range(1,n+1):
#     for j in range(1,n+2-i):
#         print(chr(64+j),end=" ")
#     print()

# # # output:
# Enter number of rows: 5
# A B C D E 
# A B C D
# A B C
# A B
# A

# ============================================================

