class Account_Details():
    
    def Create_Bank_Account(self):
        print("================================\n")
        print("      CREATE BANK ACCOUNT\n")
        print("================================\n")
        name = input("Enter account holder name: ")
        acc_no = int(input("Enter account number: "))
        initial_deposit = int(input("Enter initial deposit amount: "))
        Account = {
            "Name" : name,
            "Account_Number" : acc_no,
            "Balance" : initial_deposit
        }
        self.BankAccount.append(Account)

    def __init__(self):
        self.BankAccount = []



    def Deposit_Money(self):
        print("================================\n")
        print("         DEPOSIT MONEY\n")
        print("================================\n")
        acc_no = int(input("Enter account number: "))
        found = False
        for Account in self.BankAccount:
            if Account["Account_Number"] == acc_no:
                found = True
                break
        if not found:
            print("No Such Account!!")
            return 
        amount_deposit = int(input("Enter amount to deposit: "))
        updated_amount = Account["Balance"] + amount_deposit
        print()
        print("Deposit successful!")
        print("Amount deposited: ",amount_deposit)
        print("Updated account balance: ",updated_amount)
        Account["Balance"] = updated_amount 
        print("================================\n")


    def Check_Account_Balance(self):
        print("================================\n")
        print("       CHECK ACCOUNT BALANCE")
        print("================================\n")
        acc_no = int(input("Enter account number:  "))
        print()
        print("--------------------------------")
        found = False
        for Account in self.BankAccount:
            if Account["Account_Number"] == acc_no:
                found = True
                print("Account Number      : ",Account["Account_Number"])
                print("Account Balance     : ",Account["Balance"])
                print("--------------------------------")
                break
        if not found:
            print("Account not found!!")
            print("--------------------------------")


    def Withdraw_Money(self):
        print("================================\n")
        print("       WITHDRAW MONEY\n")
        print("================================\n")
        acc_no = int(input("Enter account number:  "))
        found = False
        for Account in self.BankAccount:
            if Account["Account_Number"] == acc_no:
                found = True
                amount_withdraw = int(input("Enter amount to withdraw: "))
                print()
                if amount_withdraw <= 0:
                    print("Enter a valid withdrawal amount!")

                elif amount_withdraw > Account["Balance"]:
                    print("Insufficient balance!")
                    print("Available balance: ", Account["Balance"])

                else:
                    print("Withdrawal successful!")
                    print("Amount withdrawn: ",amount_withdraw)
                    print("Updated account balance: ",Account["Balance"] - amount_withdraw)
                    print("================================\n")
                break

        if not found:
            print("Account Not Found!!!")




    def Display_Account_Details(self):
        print("================================\n")
        print("       ACCOUNT DETAILS")
        print("================================\n")
        acc_no = int(input("Enter account number:  "))
        print()
        print("--------------------------------")
        found = False
        for Account in self.BankAccount:
            if Account["Account_Number"] == acc_no:
                found = True
                print("Account Holder Name : ",Account["Name"])
                print("Account Number      : ",Account["Account_Number"])
                print("Account Balance     : ",Account["Balance"])
                print("--------------------------------")
                break
        if not found:
            print("Account not found!!")
            print("--------------------------------")

 
    def Exit(self):
        print("================================\n")
        print("   Thank you for using our\n")
        print("     BANK ACCOUNT SYSTEM!\n")
        print("           Goodbye!\n")
        print("================================\n")


def main():
    detail = Account_Details()
    while True:
        print("================================")
        print("      BANK ACCOUNT SYSTEM\n")
        print("================================\n")

        print("1. Create Bank Account")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Check Account Balance")
        print("5. Display Account Details")
        print("6. Exit\n")
        print("================================")

        while True:
            try:
                choice = int(input("Enter your choice (1-7): "))
                break
            except  ValueError:
                print("Enter valid input.")
                continue

        if choice == 1:
            detail.Create_Bank_Account()

        elif choice == 2:
            detail.Deposit_Money()

        elif choice == 3:
            detail.Withdraw_Money()

        elif choice == 4:
            detail.Check_Account_Balance()

        elif choice == 5:
            detail.Display_Account_Details()

        elif choice == 6:
            detail.Exit()
            break

        else:
            print("Invalid Choice.")

if __name__ == "__main__":
    main()
