# Q10. (Mini Project - Combined)
# String Analyzer Program

# Take a string input from the user
user_string = input("Enter a string: ")
# 1. Print the length of the string
print("\n1. Length of the string:", len(user_string))
# 2. Print first half and second half using slicing
middle = len(user_string) // 2
print("\n2. String Halves:")
print("First Half :", user_string[:middle])
print("Second Half:", user_string[middle:])
shr# 3. Check if the word "python" is present (case insensitive)
print("\n3. Checking for the word 'python':")
# Convert the string to lowercase for case-insensitive comparison
if "python" in user_string.lower():
    print("'python' is present in the string.")
else:
    print("'python' is NOT present in the string.")

# 4. Print all characters with their positive and negative indices
print("\n4. Characters with Positive and Negative Indices:")

string_length = len(user_string)

for i in range(string_length):
    negative_index = i - string_length
    print("Positive Index:", i,
          "| Negative Index:", negative_index,
          "| Character:", user_string[i])

# 5. Print the string in reverse
print("\n5. String in Reverse:")
for i in range(len(user_string) - 1, -1, -1):
    print(user_string[i], end="")

print()  # Move cursor to the next line