# Linear Search
def linear_search(lst, x):
    for i in lst:
        if i == x:
            return True
    return False

# Binary Search (list must be sorted)
def binary_search(lst, x):
    low, high = 0, len(lst) - 1
    while low <= high:
        mid = (low + high) // 2
        if lst[mid] == x:
            return True
        elif lst[mid] < x:
            low = mid + 1
        else:
            high = mid - 1
    return False

lst = [12, 33, 45, 67, 89, 98]
x = int(input("Enter element to search: "))

print("Linear Search:", linear_search(lst, x))
print("Binary Search:", binary_search(sorted(lst), x))
