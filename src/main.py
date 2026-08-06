from expense import Expense

expenses = []


def add_expense():

    expense_id = int(input("Enter Expense ID: "))
    title = input("Enter Expense Title: ")
    amount = float(input("Enter Amount: "))
    category = input("Enter Category: ")

    expense = Expense(expense_id, title, amount, category)

    expenses.append(expense)

    print("Expense added successfully!")


def view_expenses():

    if len(expenses) == 0:
        print("No expenses found.")
        return

    for expense in expenses:
        expense.display_expense()


while True:

    print("\n========== Expense Tracker ==========")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        add_expense()

    elif choice == 2:
        view_expenses()

    elif choice == 3:
        print("Thank you!")
        break

    else:
        print("Invalid Choice!")