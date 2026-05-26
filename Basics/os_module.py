import os

# Get current working directory
# path = os.getcwd()
path = "C:\Project"

# Print all files and folders in the directory
contents = os.listdir(path)

print("Contents of directory:", path)
for item in contents:
    print(item)
