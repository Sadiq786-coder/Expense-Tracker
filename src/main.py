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

def search_expense():

    expense_id = int(input("Enter Expense ID to search: "))

    for expense in expenses:

        if expense.expense_id == expense_id:
            expense.display_expense()
            return

    print("Expense not found!")

def delete_expense():

    expense_id = int(input("Enter Expense ID to delete: "))

    for expense in expenses:

        if expense.expense_id == expense_id:

            expenses.remove(expense)

            print("Expense deleted successfully!")

            return

    print("Expense not found!")

def update_expense():

    expense_id = int(input("Enter Expense ID to update: "))

    for expense in expenses:

        if expense.expense_id == expense_id:

            print("Enter new details:")

            expense.title = input("Enter new title: ")
            expense.amount = float(input("Enter new amount: "))
            expense.category = input("Enter new category: ")

            print("Expense updated successfully!")

            return

    print("Expense not found!")
    
while True:

    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Search Expense")
    print("4. Delete Expense")
    print("5. Update Expense")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        add_expense()

    elif choice == 2:
        view_expenses()

    elif choice == 3:
        search_expense()
    
    elif choice == 4:
        delete_expense()
    
    elif choice == 5:
        update_expense()
            
    elif choice == 6:
        print("Thank you!")
        break

    else:
        print("Invalid Choice!")