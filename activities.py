# with open("file.txt", "w") as file:
#     file.write("We are learning alternate way of file handling")
# file.close()

# with open("file.txt", "r") as file:
#     all_line = file.readlines()
#     for line in all_line:
#         words = line.split()
#         print(words)
# file.close()

# file = open("New_File.txt", "x")
# file.close()

# import os
# print("Checking the file is exists or not...")
# if os.path.exists('files.txt'):
#     print("The file exists")
# else:
#     print("The file dosen't exists")

import os
os.remove("New_File.txt")
os.rmdir("my_folder")