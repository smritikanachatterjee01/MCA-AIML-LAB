# 6. Count characters, vowels, and blanks in a text


text = input("Enter a line of text: ")

vowels = "aeiouAEIOU"
num_chars = len(text)
num_vowels = sum(1 for ch in text if ch in vowels)
num_spaces = text.count(" ")

print("Number of characters:", num_chars)
print("Number of vowels:", num_vowels)
print("Number of blank spaces:", num_spaces)