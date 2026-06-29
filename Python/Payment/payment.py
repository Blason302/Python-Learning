from abc import ABC, abstractmethod

class PaymentMethod(ABC):
    @abstractmethod
    def process_payment(self,amount):
        pass

    def log_transaction(self,amount):
        print(f"Trasaction of Amount : {amount}")
    
class CreditCard(PaymentMethod):
    def process_payment(self,amount):
        print(f"Charging {amount} to Credit Card")
       
class UPI(PaymentMethod):
    def process_payment(self,amount):
        print(f"Processing {amount} Via UPI")

Pay1 = CreditCard()
Pay2 = UPI()
Pay1.process_payment(500)
Pay2.process_payment(500)
Pay2.log_transaction(500)
Pay1.log_transaction(500)