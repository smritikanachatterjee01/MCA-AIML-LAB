# 7. Numbers divisible by 7 but not by 5 (1000–2000)


def find_numbers():
    for num in range(1000, 2001):
        if num % 7 == 0 and num % 5 != 0:
            print(num, end=" ")

find_numbers()