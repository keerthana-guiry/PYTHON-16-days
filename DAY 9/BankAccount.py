#Create a BankAccount with deposit() and withdraw(), rejecting invalid amounts and overdrafts.
class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Invalid deposit amount")
        else:
            self.balance += amount
            print("Deposit successful!")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount")
        elif amount > self.balance:
            print("Insufficient balance!")
        else:
            self.balance -= amount
            print("Withdrawal successful!")

    def display_balance(self):
        print("Account Holder:", self.name)
        print("Available Balance:", self.balance)

# Create an object
account1 = BankAccount("Keerthana", 5000)

account1.display_balance()

account1.deposit(2000)
account1.display_balance()

account1.withdraw(1000)
account1.display_balance()

account1.withdraw(10000)
account1.deposit(-500)