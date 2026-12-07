import pandas as pd

class Expense():
     def __init__(self, Amount, Category, Note):
         self.Amount = Amount
         self.Category = Category
         self.Note = Note

class Tracker():
    def __init__(self):
        self.Expense = []

    def Add_expense(self):
        Amount = int(input("Enter amount: "))
        Category = input("Enter category (food/travel/etc.): ")
        Note = input("Enter note: ")
        my_expense = Expense(Amount, Category, Note)
        self.Expense.append(my_expense)
        print("Expense added successfully!")

    def View_expenses(self):
        if(len(self.Expense) == 0):
            print("No expenses yet.")
        else:
            row = []
            for iteam in self.Expense:
                row.append({ "Category":iteam.Category, "Amount":iteam.Amount, "Note":iteam.Note })
            df = pd.DataFrame(row)
            print(df)

    def Delete_expense():
        if(len(self.Expense) == 0):
            print("No expenses yet.")

        for iteam in  self.Expense:
            row.append({"Category":iteam.Category, "Amount":iteam.Amount, "Note":iteam.Note })
            df = pd.DataFrame(row)
            print(df)

        Delete_expense = int(input("Enter the number of the expense to delete: "))
        
        if(Delete_expense < 0 or Delete_expense >= len(self.Expense)):
            print("Invalid number. No such expense.")
        
        else:
            self.Expense.pop(Delete_expense)
            print("Expense deleted successfully!")
            
    def Total_spending():
        if(len(Expense) == 0):
            print("No expenses yet.")

        totals = {}
        overall = 0
        for item in self.Expense:
               

           



def main():
    trac = Tracker()

    while(1):
        print("===== EXPENSE TRACKER =====\n")
        print("1. Add expense")
        print("2. View all expenses")
        print("3. Delete an expense")
        print("4. Total spending by category")
        print("5. Exit")

        choice = int(input("Enter your choice: "))

        if(choice == 1):
            trac.Add_expense()

        elif(choice == 2):
            trac.View_expenses()

        elif(choice == 3):
            trac.Delete_expense()

        elif(choice == 4):
            trac.Total_spending()

        elif(choice == 5):
            break

        else:
            print("Invalid Choice.\n")

if __name__ == "__main__":
    main()
