# Q2.py

def analyze_string(text):
    print("Length of string:", len(text))
    print("Uppercase:", text.upper())
    print("Lowercase:", text.lower())
    print("Reversed:", text[::-1])


# Input from user
word = input("Enter a string: ")

analyze_string(word)