# Bubble Sort with iterations
def bubble_sort(lst):
    print("\nBubble Sort:")
    for i in range(len(lst)):
        for j in range(len(lst) - i - 1):
            if lst[j] > lst[j + 1]:
                lst[j], lst[j + 1] = lst[j + 1], lst[j]
            print(f"Pass {i+1}, Step {j+1}: {lst}")
    return lst

# Selection Sort with iterations
def selection_sort(lst):
    print("\nSelection Sort:")
    for i in range(len(lst)):
        min_idx = i
        for j in range(i + 1, len(lst)):
            if lst[j] < lst[min_idx]:
                min_idx = j
        lst[i], lst[min_idx] = lst[min_idx], lst[i]
        print(f"Pass {i+1}: {lst}")
    return lst

# Insertion Sort with iterations
def insertion_sort(lst):
    print("\nInsertion Sort:")
    for i in range(1, len(lst)):
        key = lst[i]
        j = i - 1
        while j >= 0 and key < lst[j]:
            lst[j + 1] = lst[j]
            j -= 1
        lst[j + 1] = key
        print(f"Pass {i}: {lst}")
    return lst

# Merge Sort with iterations
def merge_sort(lst, depth=0):
    indent = "  " * depth
    if len(lst) > 1:
        mid = len(lst) // 2
        L = lst[:mid]
        R = lst[mid:]

        print(f"{indent}Splitting: {lst}")
        merge_sort(L, depth+1)
        merge_sort(R, depth+1)

        i = j = k = 0
        while i < len(L) and j < len(R):
            if L[i] < R[j]:
                lst[k] = L[i]
                i += 1
            else:
                lst[k] = R[j]
                j += 1
            k += 1

        while i < len(L):
            lst[k] = L[i]
            i += 1
            k += 1
        while j < len(R):
            lst[k] = R[j]
            j += 1
            k += 1
        print(f"{indent}Merging: {lst}")
    return lst

# Quick Sort with iterations
def quick_sort(lst, depth=0):
    indent = "  " * depth
    if len(lst) <= 1:
        return lst
    else:
        pivot = lst[0]
        less = [x for x in lst[1:] if x <= pivot]
        greater = [x for x in lst[1:] if x > pivot]
        print(f"{indent}Pivot: {pivot}, Less: {less}, Greater: {greater}")
        return quick_sort(less, depth+1) + [pivot] + quick_sort(greater, depth+1)

# Test list
nums = [64, 25, 12, 22, 11]

# Running all sorts
bubble_sort(nums.copy())
selection_sort(nums.copy())
insertion_sort(nums.copy())
print("\nMerge Sort:")
merge_sort(nums.copy())
print("\nQuick Sort:")
print(quick_sort(nums.copy()))
