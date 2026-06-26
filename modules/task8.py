# Student Management System using Dictionary

# Empty dictionary to store student records
students = {}

while True:
    # Display menu
    print("\n===== Student Management System =====")
    print("1. Add New Student")
    print("2. Update Marks")
    print("3. Search Student")
    print("4. Display All Students")
    print("5. Remove Student")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    # 1. Add new student
    if choice == 1:
        roll = input("Enter Roll Number: ")
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        marks = float(input("Enter Marks: "))

        # Store details in nested dictionary
        students[roll] = {
            "Name": name,
            "Age": age,
            "Marks": marks
        }

        print("Student Added Successfully!")

    # 2. Update marks
    elif choice == 2:
        roll = input("Enter Roll Number: ")

        if roll in students:
            new_marks = float(input("Enter New Marks: "))
            students[roll].update({"Marks": new_marks})
            print("Marks Updated Successfully!")
        else:
            print("Student Not Found!")

    # 3. Search student
    elif choice == 3:
        roll = input("Enter Roll Number: ")

        student = students.get(roll)

        if student:
            print("\nStudent Details:")
            print("Name :", student["Name"])
            print("Age  :", student["Age"])
            print("Marks:", student["Marks"])
        else:
            print("Student Not Found!")

    # 4. Display all students
    elif choice == 4:
        if len(students) == 0:
            print("No Student Records Available.")
        else:
            print("\n----- Student Records -----")
            for roll, details in students.items():
                print("Roll Number :", roll)
                print("Name        :", details["Name"])
                print("Age         :", details["Age"])
                print("Marks       :", details["Marks"])
                print("--------------------------")

    # 5. Remove student
    elif choice == 5:
        roll = input("Enter Roll Number: ")

        removed = students.pop(roll, None)

        if removed:
            print("Student Removed Successfully!")
        else:
            print("Student Not Found!")

    # 6. Exit
    elif choice == 6:
        print("Thank You! Program Ended.")
        break

    # Invalid choice
    else:
        print("Invalid Choice! Please Try Again.")