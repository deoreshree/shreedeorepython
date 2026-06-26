# ==========================================
# SIMPLE LIBRARY MANAGEMENT SYSTEM
# Created By: Shree Deore
# ==========================================

# Book Class
class Book:

    # Constructor
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.status = "Available"

    # Issue Book
    def issue_book(self):
        if self.status == "Available":
            self.status = "Issued"
            print("Book issued successfully.")
        else:
            print("Book is already issued.")

    # Return Book
    def return_book(self):
        if self.status == "Issued":
            self.status = "Available"
            print("Book returned successfully.")
        else:
            print("Book is already available.")

    # Display Book Information
    def show_info(self):
        print(f"Title  : {self.title}")
        print(f"Author : {self.author}")
        print(f"Status : {self.status}")
        print("-" * 30)


# List to store book objects
library = []

# ------------------------------------------
# Add New Book
# ------------------------------------------
def add_book():

    title = input("Enter Book Title: ")
    author = input("Enter Author Name: ")

    book = Book(title, author)
    library.append(book)

    print("Book added successfully.")


# ------------------------------------------
# Issue Book
# ------------------------------------------
def issue_book():

    title = input("Enter Book Title to Issue: ")

    for book in library:
        if book.title.lower() == title.lower():
            book.issue_book()
            return

    print("Book not found.")


# ------------------------------------------
# Return Book
# ------------------------------------------
def return_book():

    title = input("Enter Book Title to Return: ")

    for book in library:
        if book.title.lower() == title.lower():
            book.return_book()
            return

    print("Book not found.")


# ------------------------------------------
# Show All Books
# ------------------------------------------
def show_books():

    if len(library) == 0:
        print("No books available.")
        return

    print("\nLibrary Books")
    print("=" * 30)

    for book in library:
        book.show_info()


# ------------------------------------------
# Main Menu
# ------------------------------------------
while True:

    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add New Book")
    print("2. Issue Book")
    print("3. Return Book")
    print("4. Show All Books")
    print("5. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_book()

    elif choice == "2":
        issue_book()

    elif choice == "3":
        return_book()

    elif choice == "4":
        show_books()

    elif choice == "5":
        print("Thank You for Using Library Management System.")
        break

    else:
        print("Invalid Choice. Please Try Again.")