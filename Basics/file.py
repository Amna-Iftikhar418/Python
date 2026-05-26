import os  # import os module for directory operations

# READ FILE 
with open("file.txt", "r") as f:  # open file in read mode
    data = f.read()  # read full content
    print(data)  # print file content

# DIRECTORY INFO 
print("Current directory:", os.getcwd())  # show current working directory
print("Files in this folder:", os.listdir())  # list all files in folder

# WRITE FILE 
st = "Hello How are you"  # string to write into file
with open("myfile.txt", "w") as f:  # open file in write mode
    f.write(st)  # write string to file

# SEARCH WORD IN FILE 
with open("file.txt", "r") as f:  # open file again
    content = f.read()  # read content
    if "Twinkle" in content:  # check if word exists
        print("The word Twinkle is present")
    else:
        print("Not present")

# REPLACE WORD IN FILE 
word = "Donkey"  # word to replace

with open("file2.txt", "r") as f:  # read file
    content = f.read()  # store content
    contentNew = content.replace(word, "######")  # replace word

with open("file2.txt", "w") as f:  # open file in write mode
    f.write(contentNew)  # write updated content

with open("file2.txt", "r") as f:  # read updated file
    content = f.read()
    print(content)  # print updated content

#  FIND WORD WITH LINE NUMBER 
with open("file3.txt", "r") as f:  # open file
    lines = f.readlines()  # read all lines

lineno = 1  # initialize line counter
for line in lines:  # loop through lines
    if "python" in line.lower():  # check word (case-insensitive)
        print(f"Python present at this line: {lineno}")  # print line number
    lineno += 1  # increment line number
