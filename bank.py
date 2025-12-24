from account import Account
from db import get_connection

class Bank:
    def __init__(self):
        self.accounts = {}
        self.load_accounts()

    def load_accounts(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT account_number, name, balance FROM Accounts")
        data = cursor.fetchall()
        for acc in data:
            self.accounts[acc[0]] = Account(acc[0], acc[1], acc[2])
        conn.close()

    def create_account(self, name):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO Accounts (name) VALUES (?)", (name,))
        conn.commit()
        account_number = cursor.lastrowid
        conn.close()
        acc = Account(account_number, name)
        self.accounts[account_number] = acc
        print(f"Account created! Account Number: {account_number}")

    def get_account(self, account_number):
        return self.accounts.get(account_number)
