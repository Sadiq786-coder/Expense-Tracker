from expense import Expense
import json

expenses = []
FILE_NAME = "src/data.json"

def save_expenses():

    expense_data = []

    for expense in expenses:
        expense_data.append(expense.to_dict())

    with open(FILE_NAME, "w") as file:
        json.dump(expense_data, file, indent=4)

    print("Data saved successfully!")
    
def load_expenses():

    try:

        with open(FILE_NAME, "r") as file:

            expense_data = json.load(file)

            for expense in expense_data:

                expense_obj = Expense(
                    expense["expense_id"],
                    expense["title"],
                    expense["amount"],
                    expense["category"]
                )

                expenses.append(expense_obj)

    except FileNotFoundError:
        pass
        

def add_expense():

    expense_id = int(input("Enter Expense ID: "))
    title = input("Enter Expense Title: ")
    amount = float(input("Enter Amount: "))
    category = input("Enter Category: ")

    expense = Expense(expense_id, title, amount, category)

    expenses.append(expense)
    save_expenses()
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
            save_expenses()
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

            save_expenses()

            print("Expense updated successfully!")

            return

    print("Expense not found!")

def expense_report():

    if len(expenses) == 0:
        print("No expenses available.")
        return

    total = 0
    categories = {}

    for expense in expenses:

        total += expense.amount

        if expense.category in categories:
            categories[expense.category] += expense.amount
        else:
            categories[expense.category] = expense.amount


    print("\n========== Expense Report ==========")

    print("Total Transactions:", len(expenses))

    print("Total Expense:", total)


    print("\nCategory Wise Report:")

    for category, amount in categories.items():

        print(category, ":", amount)
        
load_expenses()

while True:

    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Search Expense")
    print("4. Delete Expense")
    print("5. Update Expense")
    print("6. Expense Report")
    print("7. Exit")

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
        expense_report()
        
    elif choice == 7:
        save_expenses()
        print("Thank you!")
        break

    else:
        print("Invalid Choice!")