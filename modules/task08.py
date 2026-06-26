# Q10. Unique Item Collector Program Using Sets

# Create an empty set to store unique items
items = set()

# Start an infinite loop for the menu
while True:

    # Display menu
    print("\n----- Unique Item Collector -----")
    print("1. Add Item")
    print("2. Remove Item")
    print("3. Show All Unique Items")
    print("4. Check if an Item Exists")
    print("5. Clear All Items")
    print("6. Exit")

    # Take user choice
    choice = int(input("Enter your choice (1-6): "))

    # Option 1: Add an item
    if choice == 1:
        item = input("Enter item to add: ")
        items.add(item)
        print("Item added successfully.")

    # Option 2: Remove an item using discard()
    elif choice == 2:
        item = input("Enter item to remove: ")
        items.discard(item)
        print("Item removed (if it existed).")

    # Option 3: Show all unique items
    elif choice == 3:
        print("Unique Items:", items)

    # Option 4: Check whether an item exists
    elif choice == 4:
        item = input("Enter item to check: ")
        if item in items:
            print(item, "is present in the set.")
        else:
            print(item, "is not present in the set.")

    # Option 5: Clear all items
    elif choice == 5:
        items.clear()
        print("All items have been cleared.")

    # Option 6: Exit the program
    elif choice == 6:
        print("Thank you! Program exited.")
        break

    # Invalid choice
    else:
        print("Invalid choice! Please enter a number between 1 and 6.")