# ==========================================
# SIMPLE CALCULATOR WITH EXCEPTION HANDLING
# Created By: Shree Deore
# ==========================================

while True:

    print("\n===== SIMPLE CALCULATOR =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == "5":
        print("Thank you for using the calculator!")
        break

    try:
        # Take two numbers from user
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        # Perform operation based on choice
        if choice == "1":
            print("Result =", num1 + num2)

        elif choice == "2":
            print("Result =", num1 - num2)

        elif choice == "3":
            print("Result =", num1 * num2)

        elif choice == "4":
            print("Result =", num1 / num2)

        else:
            print("Invalid choice! Please select 1 to 5.")

    except ValueError:
        print("Error: Please enter valid numeric values.")

    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")

    finally:
        print("Operation attempted.")