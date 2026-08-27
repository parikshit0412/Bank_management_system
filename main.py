
import json
import random
import string
from pathlib import Path

# Data directory path
data_path = Path("data")
# Ensure the data directory exists
data_path.mkdir(exist_ok=True)

class Bank:
    database = 'data.json'
    data = []
    try:
        if Path(database).exists():
            with open(database) as fs:
                content = fs.read().strip()
                if content:
                    data = json.loads(content)
        else:
            print("The Data isn't there yet")
    except Exception as err:
        print(f" an exception occurred: {err}")
    
    @classmethod
    def __update(cls):
        with open(cls.database, 'w') as fs:
            json.dump(cls.data, fs, indent=4)
    @classmethod
    def __accountgenerate(cls):
        alpha = random.choices(string.ascii_letters, k=3)
        num = random.choices(string.digits, k=3)
        spchar = random.choices("!@#$%^&*",k=1)
        id = alpha+num+spchar
        random.shuffle(id)
        return "".join(id)
        

    
    def createaccount(self):
        info = {
            "name": input("Enter your name: "),
            "age": int(input("Enter your age: ")),
            "email": input("Enter your email: "),
            "pin": int(input("Enter your pin: ")),
            "balance": 0,
            "account_number": Bank.__accountgenerate()
        }
        if info['age'] < 18 or len(str(info['pin'])) != 4:
            print("You are not eligible for creating an account")
        else:
            print("Account created successfully")
            for i in info:
                print(f"{i}: {info[i]}")
            print("please note down your account number")   
            
            Bank.data.append(info)
            Bank.__update() 
    
    def deposit(self):
        account_number = input("Enter your account number: ")
        pin = int(input("Enter your pin: "))
        
        userdata = [i for i in Bank.data if i['account_number'] == account_number and i['pin'] == pin]
        if not userdata:
            print("Account not found")
            return
            
        amount = int(input("Enter the amount to deposit: "))
        if amount <= 0:
            print("Invalid amount")
        else:
            userdata[0]['balance'] += amount
            Bank.__update()
            print("Amount deposited successfully")
            print(f"Available balance: {userdata[0]['balance']}")
    
    def withdraw(self):
        account_number = input("Enter your account number: ")
        pin = int(input("Enter your pin: "))
        
        userdata = [i for i in Bank.data if i['account_number'] == account_number and i['pin'] == pin]
        if not userdata:
            print("Account not found")
            return
        
        amount = int(input("Enter the amount to withdraw: "))
        if amount <= 0:
            print("Invalid amount")
        elif amount > userdata[0]['balance']:
            print("Insufficient balance")
        else:
            userdata[0]['balance'] -= amount
            Bank.__update()
            print("Amount withdrawn successfully")
            print(f"Available balance: {userdata[0]['balance']}")
    
    def checkbalance(self):
        account_number = input("Enter your account number: ")
        pin = int(input("Enter your pin: "))
        
        userdata = [i for i in Bank.data if i['account_number'] == account_number and i['pin'] == pin]
        if not userdata:
            print("Account not found")
            return
        else:
            for i in userdata[0]:
                print(f"{i}: {userdata[0][i]}")
    def update(self):
        account_number = input("Enter your account number: ")
        pin = int(input("Enter your pin: "))
        
        userdata = [i for i in Bank.data if i['account_number'] == account_number and i['pin'] == pin]
        if not userdata:
            print("Account not found")
            return
        
        print("You cannot change age, account number, or balance.")
        print("Fill in the details to change, or leave blank/press Enter to keep unchanged.")
        
        name = input("Enter your name: ").strip()
        email = input("Enter your email: ").strip()
        pin_input = input("Enter your pin: ").strip()
        
        if name:
            userdata[0]['name'] = name
        if email:
            userdata[0]['email'] = email
        if pin_input:
            if len(pin_input) == 4 and pin_input.isdigit():
                userdata[0]['pin'] = int(pin_input)
            else:
                print("Invalid PIN! PIN must be a 4-digit number. PIN was not updated.")
                
        Bank.__update()
        print("Data updated successfully")
    def close(self):
        account_number = input("Enter your account number: ")
        pin = int(input("Enter your pin: "))
        
        userdata = [i for i in Bank.data if i['account_number'] == account_number and i['pin'] == pin]
        if not userdata:
            print("Account not found")
            return
        
        confirm = input(f"Are you sure you want to permanently close account {account_number}? (y/n): ").strip().lower()
        if confirm in ['y', 'yes']:
            Bank.data.remove(userdata[0])
            Bank.__update()
            print("Account closed successfully")
        else:
            print("Account closure cancelled.")
user = Bank()
print("Press 1 for creating an account")
print("Press 2 for depositing money")
print("Press 3 for withdrawing money")
print("Press 4 for checking balance")
print("Press 5 for updating the details")
print("Press 6 for closing an account")

choice = int(input("Enter your choice: "))

if choice == 1:
    user.createaccount()
elif choice == 2:
    user.deposit()
elif choice == 3:
   user.withdraw()
elif choice == 4:
    user.checkbalance()
elif choice == 5:
    user.update()
elif choice == 6:
    user.close()
else:
    print("Invalid choice")