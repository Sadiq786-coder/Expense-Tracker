class Expense:

    def __init__(self, expense_id, title, amount, category):
        self.expense_id = expense_id
        self.title = title
        self.amount = amount
        self.category = category


    def display_expense(self):

        print("---------------------------")
        print("Expense ID :", self.expense_id)
        print("Title      :", self.title)
        print("Amount     :", self.amount)
        print("Category   :", self.category)


    def to_dict(self):

        return {
            "expense_id": self.expense_id,
            "title": self.title,
            "amount": self.amount,
            "category": self.category
        }