class BalenceException(Exception):
    pass 

class bankAccount:
    def __init__(self, initalamount, acctname):
        self.balance = initalamount
        self.name = acctname
        print(f"Account created for <<{self.name}>> with initial balance of ${self.balance:.2f}")

    def getbalance(self):
        print(f"\nAccount <<'{self.name}'>> balance = ${self.balance:.2f}")

    def deposit(self, amount):
        self.balance = self.balance + amount
        self.getbalance()
        print("deposit complete.")

    def viableTransaction(self, amount):
        if self.balance >= amount:
            return
        else:
            raise BalenceException(f"\n sorry account '{self.name}' only has balence '{self.balance:.2f}'")
        
    def withdrow(self, amount):
        try:
            self.viableTransaction(amount)
            self.balance = self.balance - amount
            self.getbalance()
            print(f"withdrow complete.")

        except BalenceException as  error:
            print(f"\n  withdrow interrupted: {error}")
            
    def trancfer(self, amount, account):
        try:
            print("\n***********\n\n beginning trancfer...")
            self.viableTransaction(amount)
            self.withdrow(amount)
            account.deposit(amount)
        except BalenceException as error:
            print (f"\n trancfer interrupted. {error}")

class InterestRewardsAcct(bankAccount):
    def deposit(self, amount):
        self.balance = self.balance + (amount * 1.05)
        self.getbalance()
        print("\n depodit complete.")
class SavingAcct(InterestRewardsAcct):
    def __init__(self, initalamount, acctname):
        super().__init__(initalamount, acctname)
        self.fee = 5

    def withdrow(self, amount):
        try:
            self.viableTransaction(amount + self.fee)
            self.balance = self.balance - (amount + self.fee)
            self.getbalance()
            print("\nwithdrow complete.")
            
        except BalenceException as error:
            print(f"\nwithdrow interupted: {error}")
            