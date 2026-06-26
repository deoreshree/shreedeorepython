# =====================================
# Student Management System
# Created By: Shree Deore
# =====================================

students = {}


# Calculate Grade
def calculate_grade(percentage):

    if percentage >= 75:
        return "A"

    elif percentage >= 60:
        return "B"

    elif percentage >= 40:
        return "C"

    else:
        return "Fail"


# Add Student
def add_student():

    roll = input("Enter Roll Number: ")

    if roll in students:
        print("Roll Number Already Exists!")
        return

    name = input("Enter Name: ")

    try:
        percentage = float(input("Enter Percentage: "))
    except:
        print("Invalid Percentage!")
        return

    grade = calculate_grade(percentage)

    students[roll] = {
        "Name": name,
        "Percentage": percentage,
        "Grade": grade
    }

    print("Student Added Successfully.")


# View All Students
def view_all():

    if len(students) == 0:
        print("No Records Found.")
        return

    print("\n------------------------------------------")
    print("ROLL\tNAME\t\tPERCENTAGE\tGRADE")
    print("------------------------------------------")

    for roll, data in students.items():
        print(
            f"{roll}\t{data['Name']}\t\t{data['Percentage']}\t\t{data['Grade']}"
        )


# Search Student
def search_student():

    roll = input("Enter Roll Number to Search: ")

    if roll in students:

        print("\nStudent Found")
        print("Name :", students[roll]["Name"])
        print("Percentage :", students[roll]["Percentage"])
        print("Grade :", students[roll]["Grade"])

    else:
        print("Student Not Found.")


# Update Student
def update_student():

    roll = input("Enter Roll Number to Update: ")

    if roll not in students:
        print("Student Not Found.")
        return

    name = input("Enter New Name: ")

    try:
        percentage = float(input("Enter New Percentage: "))
    except:
        print("Invalid Percentage!")
        return

    grade = calculate_grade(percentage)

    students[roll]["Name"] = name
    students[roll]["Percentage"] = percentage
    students[roll]["Grade"] = grade

    print("Record Updated Successfully.")


# Delete Student
def delete_student():

    roll = input("Enter Roll Number to Delete: ")

    if roll in students:
        del students[roll]
        print("Student Deleted Successfully.")
    else:
        print("Student Not Found.")


# Menu Function
def show_menu():

    print("\n========== STUDENT MANAGEMENT ==========")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    return input("Enter Choice: ")


# Main Program
while True:

    choice = show_menu()

    if choice == "1":
        add_student()

    elif choice == "2":
        view_all()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        print("Thank You!")
        break

    else:
        print("Invalid Choice.")