# Q10. (Mini Project - Combined Concepts)
# Student Marks Manager Program

# Creating an empty list to store marks
marks = []

# Taking 5 subject marks as input from the user
for i in range(5):
    mark = int(input(f"Enter marks for Subject {i + 1}: "))
    marks.append(mark)

# Printing the list of marks
print("\nMarks List:", marks)

# Adding one more subject mark using append()
new_mark = int(input("Enter marks for one more subject: "))
marks.append(new_mark)

# Printing the updated list
print("Updated Marks List:", marks)

# Finding and printing the highest and lowest marks
print("Highest Marks:", max(marks))
print("Lowest Marks:", min(marks))

# Sorting the marks in descending order
marks.sort(reverse=True)
print("Marks in Descending Order:", marks)

# Calculating and printing the average marks
average = sum(marks) / len(marks)
print("Average Marks:", average)

# Printing the total number of subjects
print("Total Number of Subjects:", len(marks))