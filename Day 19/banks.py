class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
    def deposit(self, amount):
        if amount <= 0:
          raise ValueError("Deposit must be positive")
        self.balance += amount
        print(f"Deposited {amount}. Balance: {self.balance}")
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("withdrawal must be positive")
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance = self.balance - amount
        print(f"Withdrew {amount}. Balance: {self.balance}")
    def show(self):
        print(f"{self.owner}: balance {self.balance}")

acc = BankAccount("Sai")
acc.deposit(1000)

acc.withdraw(500)
acc.show()

try:
    acc.withdraw(5000)          # more than the balance
except ValueError as e:
    print(f"Error: {e}")

try:
    acc.deposit(-100)           # negative deposit
except ValueError as e:
    print(f"Error: {e}")

acc.withdraw(500)               # exactly the whole balance
acc.show()                      # Sai: balance 0