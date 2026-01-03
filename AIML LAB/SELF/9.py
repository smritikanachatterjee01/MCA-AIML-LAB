# 1. Accept comma-separated numbers → list & tuple


values = input("Enter comma-separated numbers: ")

num_list = values.split(",")
num_tuple = tuple(num_list)

print(num_list)
print(num_tuple)
