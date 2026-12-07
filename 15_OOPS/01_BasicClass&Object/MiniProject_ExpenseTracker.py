class Tracker:



def main():

    while(1):
        print("===== EXPENSE TRACKER =====")
        print("1. Add expense")
        print("2. View all expenses")
        print("3. Delete expense")
        print("4. Total by category")
        print("5. Search / filter")
        print("6. Monthly summary")
        print("7. Exit")
        choice = input("Enter your choice: ")

        if(choice == 1):
            Tracker.add_expense()

        elif(choice == 2):
            Tracker.view_all_expense()

        elif(choice == 3):
            Tracker.delete_expense()

        elif(choice == 4):
            Tracker.total_category()

        elif(choice == 5):
            Tracker.search()

        elif(choice == 6):
            Tracker.monthly_summary()

        elif(choice == 7):
            Tracker.eixt()
            break

        else:
            print("Invalid Choice")


