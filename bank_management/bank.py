class BankAccount:
    def __init__(self,account_holder,balance):
        self.account_holder=account_holder
        if balance <0:
            raise ValueError ("Invalid Initial Balance.")
        else:
            self.__balance = balance

    def get_balance(self):
        return self.__balance

    def deposit(self,amount):
        if amount<=0:
            return "Invalid Amount."
        else:
            self.__balance += amount

    def withdraw(self,amount):
        if amount<=0:
            return "Invalid Amount"
        elif amount > self.__balance:
            return "Not Enough Amount."
        else:
            self.__balance -= amount


b1=BankAccount("Naitik",90000)
print(b1.account_holder,b1.get_balance())
b1.deposit(500)
print(b1.get_balance())
print(b1.withdraw(100000))
print(b1.get_balance())
