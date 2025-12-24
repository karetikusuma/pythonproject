from bank import Bank
from db import create_tables

create_tables()
bank = Bank()

def menu():
    print("\n--- Bank Management System ---")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Show Balance")
    print("5. Mini Statement")
    print("6. Exit")

def main():
    while True:
        menu()
        choice = input("Enter choice: ")

        if choice == "1":
            name = input("Enter your name: ")
            bank.create_account(name)

        elif choice == "2":
            acc_num = int(input("Enter account number: "))
            acc = bank.get_account(acc_num)
            if acc:
                amount = float(input("Enter amount to deposit: "))
                acc.deposit(amount)
            else:
                print("Account not found!")

        elif choice == "3":
            acc_num = int(input("Enter account number: "))
            acc = bank.get_account(acc_num)
            if acc:
                amount = float(input("Enter amount to withdraw: "))
                acc.withdraw(amount)
            else:
                print("Account not found!")

        elif choice == "4":
            acc_num = int(input("Enter account number: "))
            acc = bank.get_account(acc_num)
            if acc:
                acc.show_balance()
            else:
                print("Account not found!")

        elif choice == "5":
            acc_num = int(input("Enter account number: "))
            acc = bank.get_account(acc_num)
            if acc:
                acc.mini_statement()
            else:
                print("Account not found!")

        elif choice == "6":
            print("Exiting...")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
