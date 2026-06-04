import csv
import json
import os
from datetime import datetime

CSV_FILE = "expenses.csv"
JSON_FILE = "expenses.json"


# Create files if they don't exist
def initialize_files():
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Amount", "Description"])

    if not os.path.exists(JSON_FILE):
        with open(JSON_FILE, "w") as file:
            json.dump([], file)


# Add Expense
def add_expense():
    category = input("Enter Category: ")
    amount = float(input("Enter Amount: "))
    description = input("Enter Description: ")

    date = datetime.now().strftime("%Y-%m-%d")

    expense = {
        "Date": date,
        "Category": category,
        "Amount": amount,
        "Description": description
    }

    # Save to CSV
    with open(CSV_FILE, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            expense["Date"],
            expense["Category"],
            expense["Amount"],
            expense["Description"]
        ])

    # Save to JSON
    with open(JSON_FILE, "r") as file:
        data = json.load(file)

    data.append(expense)

    with open(JSON_FILE, "w") as file:
        json.dump(data, file, indent=4)

    print("\nExpense Added Successfully!\n")


# View Expenses
def view_expenses():
    try:
        with open(JSON_FILE, "r") as file:
            expenses = json.load(file)

        if not expenses:
            print("\nNo expenses found.\n")
            return

        print("\n------ Expense Records ------")
        for i, expense in enumerate(expenses, start=1):
            print(f"\nID: {i}")
            print(f"Date: {expense['Date']}")
            print(f"Category: {expense['Category']}")
            print(f"Amount: ₹{expense['Amount']}")
            print(f"Description: {expense['Description']}")
        print()

    except Exception as e:
        print("Error:", e)


# Delete Expense
def delete_expense():
    with open(JSON_FILE, "r") as file:
        expenses = json.load(file)

    if not expenses:
        print("\nNo expenses to delete.\n")
        return

    view_expenses()

    try:
        index = int(input("Enter Expense ID to Delete: ")) - 1

        if index < 0 or index >= len(expenses):
            print("Invalid ID!")
            return

        deleted = expenses.pop(index)

        with open(JSON_FILE, "w") as file:
            json.dump(expenses, file, indent=4)

        # Update CSV file
        with open(CSV_FILE, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Amount", "Description"])

            for exp in expenses:
                writer.writerow([
                    exp["Date"],
                    exp["Category"],
                    exp["Amount"],
                    exp["Description"]
                ])

        print(f"\nDeleted Expense: {deleted['Category']} - ₹{deleted['Amount']}\n")

    except ValueError:
        print("Please enter a valid number.")


# Monthly Summary
def monthly_summary():
    with open(JSON_FILE, "r") as file:
        expenses = json.load(file)

    if not expenses:
        print("\nNo expenses found.\n")
        return

    total = 0

    for expense in expenses:
        total += float(expense["Amount"])

    print("\n------ Expense Summary ------")
    print(f"Total Expenses: ₹{total:.2f}")

    category_totals = {}

    for expense in expenses:
        category = expense["Category"]
        amount = float(expense["Amount"])

        category_totals[category] = category_totals.get(category, 0) + amount

    print("\nCategory Wise Spending:")
    for category, amount in category_totals.items():
        print(f"{category}: ₹{amount:.2f}")

    print()


# Main Menu
def main():
    initialize_files()

    while True:
        print("====== PERSONAL EXPENSE TRACKER ======")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Delete Expense")
        print("4. Monthly Summary")
        print("5. Exit")

        choice = input("\nEnter Your Choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            delete_expense()

        elif choice == "4":
            monthly_summary()

        elif choice == "5":
            print("\nThank You for Using Expense Tracker!")
            break

        else:
            print("\nInvalid Choice! Try Again.\n")


if __name__ == "__main__":
    main()