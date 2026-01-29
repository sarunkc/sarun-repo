class Bankaccount:
    def _int_(self,accNo,money=0):
     self._acc_number = accNo
     self._balance = money

    def get_account(self):
        return self._acc_number
    
    def get_balance(self):
        return self._balance
    
    def deposite(self,amount):
        self._balance += amount

    def withdraw(self,amount):
        self._balance -= amount

    def transfer(self,amount,acc):
        self._balance -= amount
        acc.deposit(amount)        



