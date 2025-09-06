class BankAcount:
    def __init__(self, owner, balance = 0):
        self.owner = owner
        self.balance = balance
        
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"deposit {amount}. current balance {self.balance}")
        else:
            print("Deposit amount must be a positive integer")
    
    def withdrew(self, amount):
        if amount > 0 and amount <= self.balance:
            self.balance -= amount
            print(f"Withdrew {amount}. current balance{self.balance}")
        
        else:
            print(f"Insufficient found to withdrew {amount} . Current balance {self.balance}")
            
account = BankAcount("Sukanto", 100)
account.deposit(150)
account.withdrew(50)
account.withdrew(100)
account.withdrew(400)
account.deposit(-10)