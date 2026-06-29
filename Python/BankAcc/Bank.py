class NotEnoughBalance(Exception):
    pass
class BankAccount: 
    def __init__(self,owner,balance):
        self.owner = owner
        self.balance = balance
    
    def __repr__(self):
        return f"Owner : {self.owner}, Balance : {self.balance}"

    def deposit(self,amount):
        self.balance += amount
        return self.balance

    def withdraw(self,amount):
        if self.balance < amount:
            raise NotEnoughBalance(F"Not enough balanc, Available Balance : {self.balance}")
        else:
            self.balance -= amount
            return self.balance
    def transport(self,other,amount):
        self.withdraw(amount)
        other.deposit(amount)
        print(f"After withdrawing {amount} from {self.owner} and depositing to {other.owner} : ")
        return f"{self.owner} Balace : {self.balance}, {other.owner} Balance : {other.balance} "
        
Owner1 = BankAccount("Blason", 1500)
Owner2 = BankAccount("Claude", 1000)
# try: 
#     print(Owner1.withdraw(1500))
# except NotEnoughBalance as e:
#     print(F"Error : {e}")
print(Owner1)
print(Owner2)
try:
   print(Owner1.transport(Owner2,2000))
except NotEnoughBalance as e:
       print(F"Error : {e}")

