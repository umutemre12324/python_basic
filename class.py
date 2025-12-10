from abc import ABC, abstractmethod

class Account(ABC):
    def __init__(self, owner, balance=0):
        self.__owner = owner
        self.__balance = balance

    @abstractmethod
    def account_type(self):
        pass

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.__balance += amount

    def withdraw(self, amount):
        if amount > self.__balance:
            raise ValueError("Insufficient balance.")
        self.__balance -= amount

    def get_balance(self):
        return self.__balance

    def get_owner(self):
        return self.__owner


class SavingsAccount(Account):
    def account_type(self):
        return "Savings Account"


class CheckingAccount(Account):
    def account_type(self):
        return "Checking Account"


class Bank:
    def __init__(self):
        self.accounts = []

    def add_account(self, account: Account):
        self.accounts.append(account)

    def show_all_accounts(self):
        for acc in self.accounts:
            print(f"{acc.get_owner()} - {acc.account_type()} - Balance: {acc.get_balance()}")

    def transfer(self, from_acc: Account, to_acc: Account, amount):
        from_acc.withdraw(amount)
        to_acc.deposit(amount)


try:
    s = SavingsAccount("Umut", 500)
    c = CheckingAccount("Emre", 1000)

    bank = Bank()
    bank.add_account(s)
    bank.add_account(c)

    c.deposit(300)
    s.withdraw(100)
    bank.transfer(c, s, 200)

    bank.show_all_accounts()

    x = int(input("Withdraw amount from Emre: "))
    c.withdraw(x)

except ValueError as e:
    print("Error:", e)
finally:
    print("Transaction finished.")
