
# ==========================================
# PERSONAL EXPENSE TRACKER
# Created By: Shree Deore
# ==========================================

# List to store all expense records
expenses = []

# ------------------------------------------
# Validate Amount
# Ensures amount is positive
# ------------------------------------------
def validate_amount():

    while True:

        try:
            amount = float(input("Enter Amount: "))

            if amount > 0:
                return amount

            print("Amount must be greater than 0!")

        except ValueError:
            print("Invalid Amount!")


# ------------------------------------------
# Add New Expense
# ------------------------------------------
def add_expense():

    description = input("Enter Description: ")
    category = input(
        "Enter Category (Food/Travel/Bills/Entertainment/Other): "
    )

    amount = validate_amount()

    date = input("Enter Date (DD-MM-YYYY): ")

    # Store expense as dictionary
    expense = {
        "description": description,
        "category": category,
        "amount": amount,
        "date": date
    }

    expenses.append(expense)

    print("Expense Added Successfully!")

    # Running total
    total = sum(item["amount"] for item in expenses)
    print("Current Total Spending: Rs.", total)


# ------------------------------------------
# View All Expenses
# ------------------------------------------
def view_expenses():

    if len(expenses) == 0:
        print("No Expenses Found!")
        return

    print("\n========= ALL EXPENSES =========")

    for i, item in enumerate(expenses, start=1):

        print(
            f"{i}. {item['description']} | "
            f"{item['category']} | "
            f"Rs.{item['amount']} | "
            f"{item['date']}"
        )


# ------------------------------------------    
# Category Wise Summary
# ------------------------------------------
def category_summary():

    summary = {}

    for item in expenses:

        category = item["category"]

        if category in summary:
            summary[category] += item["amount"]
        else:
            summary[category] = item["amount"]

    print("\n====== CATEGORY SUMMARY ======")

    for category, total in summary.items():

        print(f"{category} : Rs.{total}")


# ------------------------------------------
# Find Top Spending Category
# ------------------------------------------
def get_top_category():

    summary = {}

    for item in expenses:

        category = item["category"]

        if category in summary:
            summary[category] += item["amount"]
        else:
            summary[category] = item["amount"]

    if len(summary) == 0:
        return None

    return max(summary, key=summary.get)


# ------------------------------------------
# Budget Report
# ------------------------------------------
def budget_report():

    total_spent = 0

    for item in expenses:
        total_spent += item["amount"]

    remaining = budget - total_spent

    percent = (total_spent / budget) * 100

    print("\n========= BUDGET REPORT =========")

    print(f"Total Spent  : Rs.{total_spent:.2f}")
    print(f"Budget Limit : Rs.{budget:.2f}")
    print(f"Remaining    : Rs.{remaining:.2f}")
    print(f"Used         : {percent:.2f}%")

    if percent >= 100:
        print("DANGER: Budget Exceeded!")

    elif percent >= 80:
        print("WARNING: Budget Usage Above 80%!")

    top = get_top_category()

    if top:
        print("Top Category :", top)


# ------------------------------------------
# Filter Expenses By Category
# Additional Challenge
# ------------------------------------------
def filter_by_category():

    category = input("Enter Category: ")

    found = False

    for item in expenses:

        if item["category"].lower() == category.lower():

            print(item)

            found = True

    if not found:
        print("No Records Found!")


# ------------------------------------------
# Most Expensive Expense
# Additional Challenge
# ------------------------------------------
def most_expensive_expense():

    if len(expenses) == 0:
        print("No Expenses Available!")
        return

    expensive = max(
        expenses,
        key=lambda x: x["amount"]
    )

    print("\nMost Expensive Expense")
    print(expensive)


# ------------------------------------------
# Average Daily Spending
# Additional Challenge
# ------------------------------------------
def average_daily_spending():

    if len(expenses) == 0:
        print("No Expenses Available!")
        return

    total = sum(item["amount"] for item in expenses)

    average = total / len(expenses)

    print(
        f"Average Spending: Rs.{average:.2f}"
    )


# ------------------------------------------
# Save Data To File
# Additional Challenge
# ------------------------------------------
def save_expenses():

    file = open("expenses.txt", "w")

    for item in expenses:

        file.write(
            f"{item['description']} | "
            f"{item['category']} | "
            f"{item['amount']} | "
            f"{item['date']}\n"
        )

    file.close()


# ------------------------------------------
# Menu
# ------------------------------------------
def show_menu():

    print("\n===== PERSONAL EXPENSE TRACKER =====")

    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Category Summary")
    print("4. Budget Report")
    print("5. Filter By Category")
    print("6. Most Expensive Expense")
    print("7. Average Spending")
    print("8. Exit")

    return input("Enter Choice: ")


# ------------------------------------------
# Main Program
# ------------------------------------------

budget = float(
    input("Enter Monthly Budget: ")
)

while True:

    choice = show_menu()

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        category_summary()

    elif choice == "4":
        budget_report()

    elif choice == "5":
        filter_by_category()

    elif choice == "6":
        most_expensive_expense()

    elif choice == "7":
        average_daily_spending()

    elif choice == "8":

        save_expenses()

        print("Expenses Saved Successfully!")
        print("Thank You!")

        break

    else:
        print("Invalid Choice!")

