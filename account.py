from db import get_connection

class Account:
    def __init__(self, account_number, name, balance=0):
        self.account_number = account_number
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        self.save_transaction("Deposit", amount)
        self.update_balance_db()
        print(f"Deposited {amount}. New balance: {self.balance}")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient balance!")
        else:
            self.balance -= amount
            self.save_transaction("Withdraw", amount)
            self.update_balance_db()
            print(f"Withdrawn {amount}. New balance: {self.balance}")

    def save_transaction(self, trans_type, amount):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO Transactions (account_number, type, amount) VALUES (?, ?, ?)",
            (self.account_number, trans_type, amount)
        )
        conn.commit()
        conn.close()

    def update_balance_db(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE Accounts SET balance=? WHERE account_number=?",
            (self.balance, self.account_number)
        )
        conn.commit()
        conn.close()

    def mini_statement(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT type, amount, timestamp FROM Transactions WHERE account_number=? ORDER BY timestamp DESC LIMIT 5",
            (self.account_number,)
        )
        transactions = cursor.fetchall()
        conn.close()
        print("---- Mini Statement ----")
        for t in transactions:
            print(f"{t[2]} | {t[0]} | {t[1]}")
        print("-----------------------")

    def show_balance(self):
        print(f"Account Balance: {self.balance}")
