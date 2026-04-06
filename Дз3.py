from abc import ABC, abstractmethod

class BankAccount(ABC):
    def __init__(self, owner, currency, balance):
        self.owner = owner
        self._currency = currency
        self.__balance = 0
        self.balance = balance

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, value):
        if value >= 0:
            self.__balance = value

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def withdraw(self, amount):
        if self.can_withdraw(amount):
            self.__balance -= amount

    @abstractmethod
    def can_withdraw(self, amount):
        pass

class SavingsAccount(BankAccount):
    def can_withdraw(self, amount):
        return 0 < amount <= self.balance

account = SavingsAccount("Ivan", "USD", 1000)
account.deposit(500)
account.withdraw(200)
print(account.balance)
