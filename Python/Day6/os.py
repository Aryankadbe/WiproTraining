import os
#get current working directory
# cwd = os.getcwd()
# print("Current working Directory:",cwd)

#change current working directory
# os.chdir("C:/Users")
# print("Changed Directory:",os.getcwd())

#List files and folders
# files = os.listdir(".")
# print("Files and Folders:", files)

#Create a Directory
# os.mkdir("DemoFolder")
# print("Folder created")

#Create Nested Directories
# os.makedirs("Parent/child/subchild")
# print("Nested folders created")

#remove nested directores
# os.removedirs("Parent/child/subchild")
# print("Nested folders removed")

#Renanme a file or folder
# os.rename("sample.txt","demo.txt")
# print("File renamed")

#Delete a file
# os.remove("demo.txt")
# print("File deleted")

#Check file or directory exists
# print(os.path.exists("newfile.txt"))

#Get file size
size = os.path.getsize("newfile.txt")
print("File size:",size,"bytes")