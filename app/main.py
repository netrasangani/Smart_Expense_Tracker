from app.database import load_expenses, save_expenses
from app.expense import Expense
from app.budget import Budget
from app.reports import ReportGenerator
from app.utils import is_valid_amount, clean_text

budget = Budget()
report = ReportGenerator()


def display_menu():
    print("\n========== SMART EXPENSE TRACKER ==========")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Delete Expense")
    print("4. Budget Summary")
    print("5. Reports")
    print("6. Exit")


def add_expense():
    expenses = load_expenses()

    expense_id = len(expenses) + 1

    amount = input("Enter Amount: ")

    if not is_valid_amount(amount):
        print("❌ Invalid amount!")
        return

    category = clean_text(input("Enter Category: "))
    description = clean_text(input("Enter Description: "))

    expense = Expense(
        expense_id,
        float(amount),
        category,
        description
    )

    expenses.append(expense.to_dict())
    save_expenses(expenses)

    print("✅ Expense added successfully!")


def view_expenses():
    expenses = load_expenses()

    if not expenses:
        print("\nNo expenses found.")
        return

    print("\n============= ALL EXPENSES =============")

    for expense in expenses:
        print(
            f"ID: {expense['expense_id']} | "
            f"{expense['category']} | "
            f"₹{expense['amount']} | "
            f"{expense['description']} | "
            f"{expense['date']}"
        )


def delete_expense():
    expenses = load_expenses()

    if not expenses:
        print("No expenses available.")
        return

    try:
        expense_id = int(input("Enter Expense ID to delete: "))
    except ValueError:
        print("Invalid ID!")
        return

    updated_expenses = [
        expense for expense in expenses
        if expense["expense_id"] != expense_id
    ]

    if len(updated_expenses) == len(expenses):
        print("Expense not found.")
        return

    save_expenses(updated_expenses)

    print("✅ Expense deleted successfully!")


def show_budget():
    expenses = load_expenses()

    total = budget.total_spent(expenses)
    remaining = budget.remaining_budget(expenses)

    print("\n========== BUDGET SUMMARY ==========")
    print(f"Budget          : ₹{budget.budget}")
    print(f"Total Spent     : ₹{total}")
    print(f"Remaining       : ₹{remaining}")

    if budget.is_budget_exceeded(expenses):
        print("⚠ WARNING: Budget Exceeded!")


def show_reports():
    expenses = load_expenses()

    if not expenses:
        print("No expenses found.")
        return

    print("\n========== REPORT ==========")

    total = report.total_expenses(expenses)
    print(f"Total Expenses : ₹{total}")

    print("\nCategory Summary")

    summary = report.category_summary(expenses)

    for category, amount in summary.items():
        print(f"{category}: ₹{amount}")

    highest = report.highest_expense(expenses)

    if highest:
        print("\nHighest Expense")
        print(highest)


def main():

    while True:

        display_menu()

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            delete_expense()

        elif choice == "4":
            show_budget()

        elif choice == "5":
            show_reports()

        elif choice == "6":
            print("\nThank you for using Smart Expense Tracker!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()