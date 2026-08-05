class account:
    def __init__(self,bal,acc):
        
        self.balance = bal
        self.account_no = acc

    def debit(self,amount):
        self.balance -= amount
        print("rs.",amount,"was debited")
        print("total amount =", self.balance)


    def credit(self,amount):
        self.balance += amount
        print("rs.",amount,"was credited.")
        print("total amount  =", self.balance)

    


acc1  = account(10000,12345)
acc1.debit(4000)