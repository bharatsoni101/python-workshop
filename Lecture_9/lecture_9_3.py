# class method
class Person:
    name = "Anonymous" # class variable

    def change_name(self, new_name): # class method
        self.name = new_name
    @classmethod
    def change_class_name(cls, new_name): # class method
        cls.name = new_name
    # def change_class_name(self, new_name): # class method
    #     Person.name = new_name
    #self__class__.name = new_name

p1 = Person()
p1.change_name("Rahul kumar")
print(p1.name)
print(Person.name)
p1.change_class_name("John Doe")
print(p1.name)
print(Person.name)

#property decorator is used to define a method as a property. A property is a special kind of attribute that computes its value when accessed.
class Strudent:
    def __init__(self, phy, chem, math):
        self.phy = phy  # private attribute
        self.chem = chem    # private attribute
        self.math = math    # private attribute
       # self.percent = str((phy + chem + math)/3)+"%"  # private attribute

    @property
    def percent(self):
        return str((self.phy + self.chem + self.math)/3)+"%"

std1 = Strudent(98, 97, 99)
print(std1.percent)  # Accessing the percent attribute directly
#now if we change the marks, percent will not be updated
std1.phy = 86
print(std1.percent)  # Accessing the percent attribute directly, but percent is not updated


# setter and getter decorators
class Employee:
    def __init__(self, name, salary):
        self.__name = name  # private attribute
        self.__salary = salary  # private attribute

    @property
    def name(self):  # getter method for name
        return self.__name

    @name.setter
    def name(self, new_name):  # setter method for name
        self.__name = new_name

    @property
    def salary(self):  # getter method for salary
        return self.__salary

    @salary.setter
    def salary(self, new_salary):  # setter method for salary
        if new_salary < 0:
            print("Salary cannot be negative.")
        else:
            self.__salary = new_salary
emp = Employee("Alice", 50000)
print(emp.name)  # Accessing name using getter
print(emp.salary)  # Accessing salary using getter
emp.name = "Bob"  # Modifying name using setter
emp.salary = 60000  # Modifying salary using setter
print(emp.name)  # Accessing modified name using getter
print(emp.salary)  # Accessing modified salary using getter
emp.salary = -1000  # Trying to set a negative salary, should print an error
print(emp.salary)  # Accessing salary to show it hasn't changed