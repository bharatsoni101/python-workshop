# del keyword is used to delete a reference to an object. If there are no more references to the object, it is garbage collected.
class Student:
    def __init__(self, name):
        self.name = name
        print(f"Student {self.name} created.")

s1 = Student("Alice")
print(s1)
del s1  # Deletes the reference to the Student object
# print(s1)  # This would raise an error since s1 is deleted
s2 = Student("Bob")
print(s2)
del s2.name  # Deletes the name attribute of the Student object
# print(s2.name)  # This would raise an error since name attribute is deleted

# private and public attributes
class Account:
    def __init__(self, account_number, acc_pass):
        self.account_number = account_number  # public attribute
        self.__acc_pass = acc_pass  # private attribute, to make attribute private, prefix it with double __(underscores)

    def reset_pass (self, old_pass, new_pass):
        if old_pass == self.__acc_pass:
            self.__acc_pass = new_pass
            print("Password updated successfully.")
        else:
            print("Old password is incorrect.")

acc = Account(123, "mypassword")
print(acc.account_number)  # Accessing public attribute
# print(acc.__acc_pass)  # This would raise an error since __acc_pass is private
acc.reset_pass("mypassword", "newpassword")  # Correct old password
acc.reset_pass("wrongpassword", "newpassword")  # Incorrect old password

# private methods are methods that cannot be accessed outside the class they are defined in.
# To make a method private, prefix its name with double underscores (__).
class Bank:
    def __init__(self, balance):
        self.balance = balance

    def __calculate_interest(self):  # private method
        return self.balance * 0.05

    def display_balance(self):
        interest = self.__calculate_interest()  # Accessing private method within the class
        print(f"Balance: {self.balance}, Interest: {interest}")
bank = Bank(1000)
bank.display_balance()
# bank.__calculate_interest()  # This would raise an error since __calculate_interest is private