
# ==========================================
# LIBRARY MANAGEMENT SYSTEM
# Created By: Shree Deore
# ==========================================

# Import date and time module
from datetime import datetime, timedelta

# Main dictionary to store all books
library = {}

# ------------------------------------------
# Function to add a new book
# ------------------------------------------
def add_book():

    isbn = input("Enter ISBN Number: ")

    # Check if ISBN already exists
    if isbn in library:
        print("Book with this ISBN already exists!")
        return

    title = input("Enter Book Title: ")
    author = input("Enter Author Name: ")

    # Store book information
    library[isbn] = {
        "title": title,
        "author": author,
        "available": True,
        "borrower": None,
        "student_id": None,
        "issue_date": None,
        "waiting_list": []
    }

    print("Book Added Successfully!")


# ------------------------------------------
# Function to issue a book
# ------------------------------------------
def issue_book():

    isbn = input("Enter ISBN Number: ")

    # Check if book exists
    if isbn not in library:
        print("Book Not Found!")
        return

    # Check availability
    if not library[isbn]["available"]:

        print("Book Already Issued!")

        # Add student to waiting list
        choice = input(
            "Do you want to join waiting list? (Y/N): "
        ).upper()

        if choice == "Y":
            name = input("Enter Your Name: ")
            library[isbn]["waiting_list"].append(name)

            print("Added to Waiting List!")

        return

    student_id = input("Enter Student ID: ")
    borrower = input("Enter Borrower Name: ")

    issue_date = datetime.now()

    # Update book status
    library[isbn]["available"] = False
    library[isbn]["borrower"] = borrower
    library[isbn]["student_id"] = student_id
    library[isbn]["issue_date"] = issue_date

    # Calculate due date (7 days)
    due_date = issue_date + timedelta(days=7)

    print("\nBook Issued Successfully!")
    print("Title :", library[isbn]["title"])
    print("Due Date :", due_date.strftime("%d-%m-%Y"))


# ------------------------------------------
# Function to calculate fine
# Rs.2 per day after 7 days
# ------------------------------------------
def calculate_fine(issue_date):

    if issue_date is None:
        return 0

    days = (datetime.now() - issue_date).days

    if days > 7:
        fine = (days - 7) * 2
        return fine

    return 0


# ------------------------------------------
# Function to return a book
# ------------------------------------------
def return_book():

    isbn = input("Enter ISBN Number: ")

    if isbn not in library:
        print("Book Not Found!")
        return

    if library[isbn]["available"]:
        print("Book is already available!")
        return

    # Calculate fine
    fine = calculate_fine(
        library[isbn]["issue_date"]
    )

    if fine > 0:
        print("Fine Amount = Rs.", fine)

    # Show waiting list student
    if len(library[isbn]["waiting_list"]) > 0:

        next_student = library[isbn]["waiting_list"].pop(0)

        print(
            "Next Student in Waiting List:",
            next_student
        )

    # Reset book details
    library[isbn]["available"] = True
    library[isbn]["borrower"] = None
    library[isbn]["student_id"] = None
    library[isbn]["issue_date"] = None

    print("Book Returned Successfully!")


# ------------------------------------------
# Function to search a book
# by ISBN, Title or Author
# ------------------------------------------
def search_book():

    keyword = input(
        "Enter ISBN, Title or Author: "
    ).lower()

    found = False

    for isbn, book in library.items():

        if (keyword in isbn.lower()
            or keyword in book["title"].lower()
            or keyword in book["author"].lower()):

            print("\nISBN :", isbn)
            print("Title :", book["title"])
            print("Author :", book["author"])

            status = (
                "Available"
                if book["available"]
                else "Issued"
            )

            print("Status :", status)

            found = True

    if not found:
        print("No Matching Book Found!")


# ------------------------------------------
# Function to display all books
# ------------------------------------------
def view_catalog():

    if len(library) == 0:
        print("No Books Available!")
        return

    print("\n========== LIBRARY CATALOG ==========")

    for isbn, book in library.items():

        status = (
            "Available"
            if book["available"]
            else "Issued"
        )

        print("\nISBN :", isbn)
        print("Title :", book["title"])
        print("Author :", book["author"])
        print("Status :", status)


# ------------------------------------------
# Function to count books
# ------------------------------------------
def count_books():

    total = len(library)

    available = 0
    issued = 0

    for book in library.values():

        if book["available"]:
            available += 1
        else:
            issued += 1

    print("\n===== LIBRARY REPORT =====")
    print("Total Books :", total)
    print("Available Books :", available)
    print("Issued Books :", issued)


# ------------------------------------------
# Function to export catalog to text file
# ------------------------------------------
def export_catalog():

    file = open("library_catalog.txt", "w")

    for isbn, book in library.items():

        status = (
            "Available"
            if book["available"]
            else "Issued"
        )

        file.write(f"ISBN : {isbn}\n")
        file.write(f"Title : {book['title']}\n")
        file.write(f"Author : {book['author']}\n")
        file.write(f"Status : {status}\n")
        file.write("-" * 30 + "\n")

    file.close()

    print("Catalog Exported Successfully!")


# ------------------------------------------
# Function to display menu
# ------------------------------------------
def show_menu():

    print("\n")
    print("====== LIBRARY MANAGEMENT SYSTEM ======")
    print("1. Add Book")
    print("2. Issue Book")
    print("3. Return Book")
    print("4. Search Book")
    print("5. View Catalog")
    print("6. Count Books")
    print("7. Export Catalog")
    print("8. Exit")

    return input("Enter Choice: ")


# ------------------------------------------
# Main Program
# ------------------------------------------
while True:

    choice = show_menu()

    if choice == "1":
        add_book()

    elif choice == "2":
        issue_book()

    elif choice == "3":
        return_book()

    elif choice == "4":
        search_book()

    elif choice == "5":
        view_catalog()

    elif choice == "6":
        count_books()

    elif choice == "7":
        export_catalog()

    elif choice == "8":
        print("Thank You!")
        break

    else:
        print("Invalid Choice! Please Try Again.")

