# Create a tuple
grades = ('A', 'B', 'A', 'C', 'A', 'B', 'D', 'A', 'B')

# Count how many times 'A' appears
print("Number of A grades:", grades.count('A'))

# Count how many times 'B' appears
print("Number of B grades:", grades.count('B'))

# Take a grade as input from the user
grade = input("Enter a grade (A/B/C/D): ")

# Count and print the entered grade
print("Number of", grade, "grades:", grades.count(grade))B