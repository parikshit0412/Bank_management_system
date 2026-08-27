"""
Bank Management System - CLI Application
"""

import json
import random
import string
from datetime import datetime
from pathlib import Path


class Bank:
    database = Path('data.json')
    data = []

    @classmethod
    def load_data(cls):
        """Loads account data from the JSON file."""
        if cls.database.exists():
            try:
                with open(cls.database, 'r', encoding='utf-8') as fs:
                    content = fs.read().strip()
                    cls.data = json.loads(content) if content else []
            except (json.JSONDecodeError, OSError) as err:
                print(f"⚠️ Error reading database: {err}")
                cls.data = []
        else:
            cls.data = []
            cls.save_data()

    @classmethod
    def save_data(cls):
        """Saves current account data back to the JSON file."""
        try:
            with open(cls.database, 'w', encoding='utf-8') as fs:
                json.dump(cls.data, fs, indent=4)
        except OSError as err:
            print(f"⚠️ Error writing database: {err}")

    @classmethod
    def generate_account_number(cls):
        """Generates a unique 7-character alphanumeric account number."""
        while True:
            alpha = random.choices(string.ascii_uppercase + string.ascii_lowercase, k=3)
            num = random.choices(string.digits, k=3)
            spchar = random.choices("!@#$%^&*", k=1)
            acc_chars = alpha + num + spchar
            random.shuffle(acc_chars)
            acc_num = "".join(acc_chars)
            # Ensure uniqueness
            if not any(acc['account_number'] == acc_num for acc in cls.data):
                return acc_num

    @classmethod
    def find_account(cls, account_number: str, pin: str):
        """Authenticates and returns the account dict if found, else None."""
        cls.load_data()
        for account in cls.data:
            if account.get('account_number') == account_number and str(account.get('pin')) == str(pin).strip():
                return account
        return None

    def createaccount(self):
        """Interactively creates a new bank account."""
        print("\n" + "=" * 45)
        print("          OPEN NEW BANK ACCOUNT          ")
        print("=" * 45)
        
        name = input("Enter your full name: ").strip()
        if not name:
            print("❌ Name cannot be empty.")
            return

        try:
            age = int(input("Enter your age: ").strip())
        except ValueError:
            print("❌ Invalid age. Please enter a valid number.")
            return

        if age < 18:
            print("❌ You must be at least 18 years old to open an account.")
            return

        email = input("Enter your email address: ").strip()
        if not email or "@" not in email:
            print("❌ Please enter a valid email address.")
            return

        pin_input = input("Enter a 4-digit PIN: ").strip()
        if len(pin_input) != 4 or not pin_input.isdigit():
            print("❌ PIN must be exactly 4 digits.")
            return
        
        account_number = Bank.generate_account_number()

        new_account = {
            "name": name,
            "age": age,
            "email": email,
            "pin": pin_input,  # Stored as string to preserve leading zeros (e.g. "0401")
            "balance": 0.0,
            "account_number": account_number,
            "transactions": [
                {
                    "type": "Account Opened",
                    "amount": 0.0,
                    "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "balance": 0.0
                }
            ]
        }

        Bank.data.append(new_account)
        Bank.save_data()

        print("\n✅ Account Created Successfully!")
        print("-" * 45)
        print(f" Account Holder : {name}")
        print(f" Account Number : {account_number}")
        print(f" Email          : {email}")
        print(f" Initial Balance: $0.00")
        print("-" * 45)
        print("📌 Please note down your account number and keep your PIN secure.\n")

    def deposit(self):
        """Deposits funds into an account."""
        print("\n" + "=" * 45)
        print("               DEPOSIT MONEY             ")
        print("=" * 45)
        account_number = input("Enter your account number: ").strip()
        pin = input("Enter your 4-digit PIN: ").strip()

        user_acc = Bank.find_account(account_number, pin)
        if not user_acc:
            print("❌ Authentication failed. Account not found or invalid PIN.")
            return

        try:
            amount = float(input("Enter the amount to deposit: $").strip())
        except ValueError:
            print("❌ Invalid amount.")
            return

        if amount <= 0:
            print("❌ Deposit amount must be greater than 0.")
            return

        user_acc['balance'] = round(user_acc.get('balance', 0.0) + amount, 2)
        
        if 'transactions' not in user_acc:
            user_acc['transactions'] = []
        user_acc['transactions'].append({
            "type": "Deposit",
            "amount": amount,
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "balance": user_acc['balance']
        })

        Bank.save_data()
        print(f"\n✅ Successfully deposited ${amount:,.2f}!")
        print(f"💰 Available Balance: ${user_acc['balance']:,.2f}\n")

    def withdraw(self):
        """Withdraws funds from an account."""
        print("\n" + "=" * 45)
        print("              WITHDRAW MONEY             ")
        print("=" * 45)
        account_number = input("Enter your account number: ").strip()
        pin = input("Enter your 4-digit PIN: ").strip()

        user_acc = Bank.find_account(account_number, pin)
        if not user_acc:
            print("❌ Authentication failed. Account not found or invalid PIN.")
            return

        try:
            amount = float(input("Enter the amount to withdraw: $").strip())
        except ValueError:
            print("❌ Invalid amount.")
            return

        if amount <= 0:
            print("❌ Withdrawal amount must be greater than 0.")
            return

        if amount > user_acc.get('balance', 0.0):
            print(f"❌ Insufficient balance! Available balance is ${user_acc.get('balance', 0.0):,.2f}.")
            return

        user_acc['balance'] = round(user_acc['balance'] - amount, 2)
        
        if 'transactions' not in user_acc:
            user_acc['transactions'] = []
        user_acc['transactions'].append({
            "type": "Withdrawal",
            "amount": amount,
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "balance": user_acc['balance']
        })

        Bank.save_data()
        print(f"\n✅ Successfully withdrawn ${amount:,.2f}!")
        print(f"💰 Remaining Balance: ${user_acc['balance']:,.2f}\n")

    def checkbalance(self):
        """Checks and displays account details and balance."""
        print("\n" + "=" * 45)
        print("             ACCOUNT DETAILS             ")
        print("=" * 45)
        account_number = input("Enter your account number: ").strip()
        pin = input("Enter your 4-digit PIN: ").strip()

        user_acc = Bank.find_account(account_number, pin)
        if not user_acc:
            print("❌ Authentication failed. Account not found or invalid PIN.")
            return

        print("-" * 45)
        print(f"  Account Number : {user_acc['account_number']}")
        print(f"  Account Holder : {user_acc['name']}")
        print(f"  Age            : {user_acc['age']}")
        print(f"  Email          : {user_acc['email']}")
        print(f"  Current Balance: ${user_acc.get('balance', 0.0):,.2f}")
        print("-" * 45)

    def update(self):
        """Updates name, email, or PIN."""
        print("\n" + "=" * 45)
        print("          UPDATE ACCOUNT DETAILS         ")
        print("=" * 45)
        account_number = input("Enter your account number: ").strip()
        pin = input("Enter your 4-digit PIN: ").strip()

        user_acc = Bank.find_account(account_number, pin)
        if not user_acc:
            print("❌ Authentication failed. Account not found or invalid PIN.")
            return

        print("ℹ️ Note: Age, Account Number, and Balance cannot be changed.")
        print("ℹ️ Press [Enter] without typing to leave a field unchanged.\n")

        new_name = input(f"Enter new name [{user_acc['name']}]: ").strip()
        new_email = input(f"Enter new email [{user_acc['email']}]: ").strip()
        new_pin = input("Enter new 4-digit PIN (leave empty to keep current): ").strip()

        updated = False

        if new_name:
            user_acc['name'] = new_name
            updated = True
        if new_email:
            if "@" in new_email:
                user_acc['email'] = new_email
                updated = True
            else:
                print("⚠️ Invalid email format; email was not changed.")
        if new_pin:
            if len(new_pin) == 4 and new_pin.isdigit():
                user_acc['pin'] = new_pin  # Stored as string
                updated = True
            else:
                print("⚠️ Invalid PIN! PIN must be a 4-digit number; PIN was not changed.")

        if updated:
            Bank.save_data()
            print("\n✅ Account details updated successfully!")
        else:
            print("\nℹ️ No changes made.")

    def close(self):
        """Closes and deletes an account after confirmation."""
        print("\n" + "=" * 45)
        print("              CLOSE ACCOUNT              ")
        print("=" * 45)
        account_number = input("Enter your account number: ").strip()
        pin = input("Enter your 4-digit PIN: ").strip()

        user_acc = Bank.find_account(account_number, pin)
        if not user_acc:
            print("❌ Authentication failed. Account not found or invalid PIN.")
            return

        if user_acc.get('balance', 0.0) > 0:
            print(f"⚠️ Notice: You still have ${user_acc.get('balance', 0.0):,.2f} in your account.")

        confirm = input(f"⚠️ Are you sure you want to PERMANENTLY delete account '{account_number}'? (y/n): ").strip().lower()
        if confirm in ['y', 'yes']:
            Bank.data.remove(user_acc)
            Bank.save_data()
            print("✅ Account closed successfully. We're sad to see you go!\n")
        else:
            print("ℹ️ Account closure cancelled.\n")


def main():
    Bank.load_data()
    bank = Bank()

    while True:
        print("\n" + "╔" + "═" * 43 + "╗")
        print("║        🏦 BANK MANAGEMENT SYSTEM          ║")
        print("╠" + "═" * 43 + "╣")
        print("║  1. Open a New Account                    ║")
        print("║  2. Deposit Money                         ║")
        print("║  3. Withdraw Money                        ║")
        print("║  4. Check Balance & Details               ║")
        print("║  5. Update Account Information            ║")
        print("║  6. Close an Account                      ║")
        print("║  7. Exit System                           ║")
        print("╚" + "═" * 43 + "╝")

        choice = input("Enter your choice (1-7): ").strip()

        if choice == '1':
            bank.createaccount()
        elif choice == '2':
            bank.deposit()
        elif choice == '3':
            bank.withdraw()
        elif choice == '4':
            bank.checkbalance()
        elif choice == '5':
            bank.update()
        elif choice == '6':
            bank.close()
        elif choice == '7':
            print("\n👋 Thank you for banking with us. Have a great day!\n")
            break
        else:
            print("❌ Invalid choice. Please enter a number between 1 and 7.")


if __name__ == "__main__":
    main()