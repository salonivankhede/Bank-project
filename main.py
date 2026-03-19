from bank import BankAccount
from utils import generate_account_number

bank = BankAccount()

while True:
    print("\n1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Check Balance")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter name: ")
        acc_no = generate_account_number(bank.accounts)
        balance = float(input("Enter initial balance: "))
        bank.create_account(acc_no, name, balance)
        print("Account created successfully!")

    elif choice == "2":
        acc_no = input("Enter account number: ")
        acc = bank.get_account(acc_no)
        if acc:
            amount = float(input("Enter amount: "))
            bank.deposit(acc_no, amount)
            print("Deposited successfully!")
        else:
            print("Account not found")

    elif choice == "3":
        acc_no = input("Enter account number: ")
        acc = bank.get_account(acc_no)
        if acc:
            amount = float(input("Enter amount: "))
            if bank.withdraw(acc_no, amount):
                print("Withdrawal successful")
            else:
                print("Insufficient balance")
        else:
            print("Account not found")

    elif choice == "4":
        acc_no = input("Enter account number: ")
        acc = bank.get_account(acc_no)
        if acc:
            print("Balance:", acc.balance)
        else:
            print("Account not found")

    elif choice == "5":
        break

    else:
        print("Please enter Valid Choice between 1-5")
        break  # you can remove this for endless loop
