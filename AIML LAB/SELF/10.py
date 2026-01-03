# 2. Copy file contents from one file to another


src_file = input("Enter source file name: ")
dest_file = input("Enter destination file name: ")

with open(src_file, 'r') as f1:
    data = f1.read()

with open(dest_file, 'w') as f2:
    f2.write(data)

print("File copied successfully.")