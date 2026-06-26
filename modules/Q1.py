# Q1.py

def count_vowels(text):
    vowels = "aeiouAEIOU"
    count = 0

    for char in text:
        if char in vowels:
            count += 1

    return count


# User input
word = input("Enter a string: ")

result = count_vowels(word)

print("Number of vowels:", result)