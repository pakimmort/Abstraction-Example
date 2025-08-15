from abc import ABC,abstractmethod
class PaymentProcessor(ABC):
    @abstractmethod
    def pay(self,amount): pass
class CardProcessor(PaymentProcessor):
    def pay(self,amount): return f"Paid {amount} via Card"
class WalletProcessor(PaymentProcessor):
    def pay(self,amount): return f"Paid {amount} via Wallet"
def checkout(processor,amount): return processor.pay(amount)
if __name__=="__main__":
    print(checkout(CardProcessor(),100))
    print(checkout(WalletProcessor(),50))
