

import json
import os
from datetime import datetime

FILE_NAME = "expenses.json"


# ------------------ Helper Functions ------------------ #
def load_expenses():
    """Load expenses from JSON file."""
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except json.JSONDecodeError:
            return []
    return []


def save_expenses(expenses):
    """Save expenses to JSON file."""
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)


def validate_date(date_str):
    """Validate date format YYYY-MM-DD."""
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def print_expense(exp, index=None):
    """Print one expense in a clean format."""
    if index is not None:
        print(
            f"{index}. Amount: ₹{exp['amount']} | Category: {exp['category']} | Date: {exp['date']} | Note: {exp['note']}"
        )
    else:
        print(
            f"Amount: ₹{exp['amount']} | Category: {exp['category']} | Date: {exp['date']} | Note: {exp['note']}"
        )


# ------------------ Main Features ------------------ #
def add_expense(expenses):
    """Add a new expense."""
    try:
        amount = float(input("Enter amount: ₹"))
        if amount <= 0:
            print("❌ Amount must be greater than 0.")
            return
    except ValueError:
        print("❌ Invalid amount. Please enter a number.")
        return

    category = input("Enter category (Food/Travel/Shopping etc.): ").strip()
    if not category:
        print("❌ Category cannot be empty.")
        return

    date = input("Enter date (YYYY-MM-DD): ").strip()
    if not validate_date(date):
        print("❌ Invalid date format. Please use YYYY-MM-DD.")
        return

    note = input("Enter note (optional): ").strip()
    if not note:
        note = "N/A"

    expense = {
        "amount": round(amount, 2),
        "category": category,
        "date": date,
        "note": note
    }

    expenses.append(expense)
    save_expenses(expenses)
    print("✅ Expense added successfully!")


def view_expenses(expenses):
    """View all expenses."""
    print("\n--- All Expenses ---")
    if len(expenses) == 0:
        print("No expenses found.")
        return

    for i, exp in enumerate(expenses, start=1):
        print_expense(exp, i)


def total_expense(expenses):
    """Show total expense."""
    total = sum(exp["amount"] for exp in expenses)
    print(f"\n💰 Total Expense: ₹{round(total, 2)}")


def filter_by_category(expenses):
    """Filter expenses by category."""
    cat = input("Enter category to filter: ").strip().lower()

    print(f"\n--- Expenses in Category: {cat.title()} ---")
    found = False

    for exp in expenses:
        if exp["category"].lower() == cat:
            print_expense(exp)
            found = True

    if not found:
        print("No expenses found in this category.")


def delete_expense(expenses):
    """Delete an expense by index."""
    if len(expenses) == 0:
        print("No expenses available to delete.")
        return

    view_expenses(expenses)

    try:
        index = int(input("Enter expense number to delete: "))
        if index < 1 or index > len(expenses):
            print("❌ Invalid expense number.")
            return
    except ValueError:
        print("❌ Please enter a valid number.")
        return

    removed = expenses.pop(index - 1)
    save_expenses(expenses)
    print("✅ Deleted Expense:")
    print_expense(removed)


# ------------------ Main Program ------------------ #
def main():
    expenses = load_expenses()

    while True:
        print("\n==============================")
        print("       EXPENSE TRACKER")
        print("==============================")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Total Expense")
        print("4. Filter by Category")
        print("5. Delete an Expense")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            view_expenses(expenses)

        elif choice == "3":
            total_expense(expenses)

        elif choice == "4":
            filter_by_category(expenses)

        elif choice == "5":
            delete_expense(expenses)

        elif choice == "6":
            print("👋 Exiting... Thank you for using Expense Tracker!")
            break

        else:
            print("❌ Invalid choice. Please enter a number between 1 and 6.")


if __name__ == "__main__":
    main()


































































