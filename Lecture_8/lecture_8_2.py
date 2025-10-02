# Abstraction, Encapsulation in Python
# Abstraction: Hiding complex implementation details and showing only the necessary parts.
# Encapsulation: Bundling data and methods that operate on the data within a single unit (class).

# example of abstraction
class Car:
    def __init__(self):
        self.acc = False
        self.brk = False
        self.clutch = False

    def start_engine(self):
        self.acc = True
        self.brk = True
        self.clutch = True
        print("Engine Started")

    def stop_engine(self):
        self.acc = False
        self.brk = False
        self.clutch = False
        print("Engine Stopped")
# example of encapsulation
carObj = Car()
carObj.start_engine()
carObj.stop_engine()
# end of the code

#Encapsulation: Bundling data and methods that operate on the data within a single unit (class).
#example of encapsulation
class BankAccount:
    def __init__(self, account_number, balance=0):
        self.__account_number = account_number  # private attribute
        self.__balance = balance  # private attribute

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited: {amount}")
        else:
            print("Deposit amount must be positive")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrew: {amount}")
        else:
            print("Insufficient funds or invalid withdrawal amount")

    def get_balance(self):
        return self.__balance
# example of encapsulation
account = BankAccount("123456789")
account.deposit(1000)
account.withdraw(500)
print(f"Current Balance: {account.get_balance()}")
# Trying to access private attributes directly will raise an AttributeError
# print(account.__balance)  # Uncommenting this line will raise an error