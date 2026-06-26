# Mini Project: Student Record Program using Tuples

# ---------- Student 1 Input ----------

# Take input from the userS
name = input("Enter Student Name: ")
roll_no = int(input("Enter Roll Number: "))
mark1 = int(input("Enter Subject 1 Marks: "))
mark2 = int(input("Enter Subject 2 Marks: "))
mark3 = int(input("Enter Subject 3 Marks: "))

# Store all information in a tuple using packing
student1 = name, roll_no, mark1, mark2, mark3

# Print the complete record
print("\nStudent Record:")
print(student1)

# Unpack the tuple
name, roll_no, subject1, subject2, subject3 = student1

# Print each value with labels
print("\nStudent Details")
print("Name        :", name)
print("Roll Number :", roll_no)
print("Subject 1   :", subject1)
print("Subject 2   :", subject2)
print("Subject 3   :", subject3)

# Use count() to check how many times a particular mark appears
search_mark = int(input("\nEnter a mark to count: "))
print("Count of", search_mark, "=", student1.count(search_mark))

# ---------- Student 2 Record ----------

# Create another student tuple
student2 = ("Rahul", 102, 85, 78, 90)

# Create a nested tuple to store multiple student records
students = (student1, student2)

# Print all student records
print("\nNested Tuple of Students:")
print(students)

# Access specific values from the nested tuple
print("\nAccessing Specific Values")
print("First Student Name :", students[0][0])
print("First Student Roll Number :", students[0][1])
print("Second Student Name :", students[1][0])
print("Second Student Subject 3 Marks :", students[1][4])