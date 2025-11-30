class BankAccount:
    _account_counter = 1

    def __init__(self, owner, balance=0):
        self.__balance = balance
        self.__owner = owner
        self.account_number = BankAccount._account_counter
        BankAccount._account_counter += 1

    def deposit(self, amount):
        self.__balance += amount

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
        else:
            print("Insufficient balance!")

    def get_balance(self):
        return self.__balance


# Test
acc = BankAccount("Mohamed", 1000)
acc.deposit(300)
acc.withdraw(500)
print("Balance:", acc.get_balance())

# Encapsulation test
# print(acc.__balance)  # ERROR
