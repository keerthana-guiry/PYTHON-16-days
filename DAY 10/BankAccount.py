
class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Deposited:", amount)
        else:
            print("Invalid deposit")

    def withdraw(self, amount):
        if amount > 0 and amount <= self.balance:
            self.balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient balance or invalid amount")


class SavingsAccount(BankAccount):
    def __init__(self, balance):
        super().__init__(balance)
        self.minimum_balance = 500

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount")
        elif self.balance - amount >= self.minimum_balance:
            self.balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Cannot withdraw! Minimum balance of 500 required.")

    def display(self):
        print("Current balance:", self.balance)


account = SavingsAccount(2000)

account.display()

account.withdraw(1000)
account.display()

account.withdraw(700)
account.display()
