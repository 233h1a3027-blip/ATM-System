
# ATM MANAGEMENT SYSTEM

class ATM:

    def __init__(self, account_holder, account_number, pin, balance):

        self.account_holder = account_holder
        self.account_number = account_number
        self.pin = pin
        self.balance = balance
        self.transactions = []

    # CHECK ACCOUNT BALANCE
    def check_balance(self):

        print("\n---------- ACCOUNT BALANCE ----------")
        print("Account Holder:", self.account_holder)
        print("Account Number:", self.account_number)
        print("Available Balance: Rs.", self.balance)

    # CASH WITHDRAWAL
    def withdraw_money(self):

        print("\n---------- CASH WITHDRAWAL ----------")

        try:
            amount = float(input("Enter Withdrawal Amount: Rs."))

            if amount <= 0:
                print("Amount must be greater than zero.")

            elif amount > self.balance:
                print("Insufficient account balance!")

            else:
                self.balance -= amount

                self.transactions.append(
                    f"Withdrawal: Rs. {amount}"
                )

                print("Please collect your cash.")
                print("Remaining Balance: Rs.", self.balance)

        except ValueError:
            print("Please enter a valid amount.")

    # CASH DEPOSIT
    def deposit_money(self):

        print("\n---------- CASH DEPOSIT ----------")

        try:
            amount = float(input("Enter Deposit Amount: Rs."))

            if amount <= 0:
                print("Deposit amount must be greater than zero.")

            else:
                self.balance += amount

                self.transactions.append(
                    f"Deposit: Rs. {amount}"
                )

                print("Money deposited successfully!")
                print("Updated Balance: Rs.", self.balance)

        except ValueError:
            print("Please enter a valid amount.")

    # MONEY TRANSFER
    def transfer_money(self):

        print("\n---------- MONEY TRANSFER ----------")

        receiver_account = input("Enter Receiver Account Number: ")

        if receiver_account == self.account_number:
            print("You cannot transfer money to your own account.")
            return

        try:
            amount = float(input("Enter Transfer Amount: Rs."))

            if amount <= 0:
                print("Transfer amount must be greater than zero.")

            elif amount > self.balance:
                print("Insufficient account balance!")

            else:
                self.balance -= amount

                self.transactions.append(
                    f"Transfer to {receiver_account}: Rs. {amount}"
                )

                print("Money transferred successfully!")
                print("Receiver Account:", receiver_account)
                print("Remaining Balance: Rs.", self.balance)

        except ValueError:
            print("Please enter a valid amount.")

    # MINI STATEMENT
    def mini_statement(self):

        print("\n---------- MINI STATEMENT ----------")

        print("Account Holder:", self.account_holder)
        print("Account Number:", self.account_number)

        if not self.transactions:
            print("No transactions available.")

        else:
            for transaction in self.transactions:
                print(transaction)

        print("------------------------------------")
        print("Current Balance: Rs.", self.balance)

    # CHANGE ATM PIN
    def change_pin(self):

        print("\n---------- CHANGE ATM PIN ----------")

        old_pin = input("Enter Current PIN: ")

        if old_pin == self.pin:

            new_pin = input("Enter New 4-Digit PIN: ")

            if len(new_pin) == 4 and new_pin.isdigit():

                confirm_pin = input("Confirm New PIN: ")

                if new_pin == confirm_pin:

                    self.pin = new_pin

                    print("ATM PIN changed successfully!")

                else:
                    print("New PIN and Confirm PIN do not match.")

            else:
                print("PIN must contain exactly 4 digits.")

        else:
            print("Incorrect current PIN!")

    # MAIN MENU
    def main_menu(self):

        attempts = 3

        print("\n================================")
        print("          WELCOME TO ATM")
        print("================================")

        # PIN AUTHENTICATION
        while attempts > 0:

            entered_pin = input("Enter Your 4-Digit ATM PIN: ")

            if entered_pin == self.pin:

                print("\nLogin successful!")
                print("Welcome,", self.account_holder)
                break

            else:

                attempts -= 1

                print("Incorrect PIN!")

                if attempts > 0:
                    print("Attempts remaining:", attempts)

                else:
                    print("Your account session is locked.")
                    return

        # ATM MENU
        while True:

            print("\n================================")
            print("             ATM MENU")
            print("================================")
            print("1. Check Account Balance")
            print("2. Cash Withdrawal")
            print("3. Cash Deposit")
            print("4. Money Transfer")
            print("5. Mini Statement")
            print("6. Change ATM PIN")
            print("7. Exit")
            print("================================")

            choice = input("Enter Your Choice: ")

            if choice == "1":
                self.check_balance()

            elif choice == "2":
                self.withdraw_money()

            elif choice == "3":
                self.deposit_money()

            elif choice == "4":
                self.transfer_money()

            elif choice == "5":
                self.mini_statement()

            elif choice == "6":
                self.change_pin()

            elif choice == "7":
                print("\nThank you for using our ATM!")
                print("Please collect your card.")
                print("Exiting application...")
                break

            else:
                print("Invalid choice! Please try again.")


# CREATE ATM OBJECT

atm = ATM(
    account_holder="Rahul",
    account_number="1234567890",
    pin="1234",
    balance=10000
)

# START ATM APPLICATION

atm.main_menu()
