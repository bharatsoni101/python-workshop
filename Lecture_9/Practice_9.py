#WAP for Circle class to create a circle with radius and color attributes in constructor.
#Also, create methods to calculate area and circumference of the circle.
import math
class Circle:
    def __init__(self, radius, color):
        self.radius = radius
        self.color = color

    def area(self):
        return math.pi * (self.radius ** 2)

    def circumference(self):
        return 2 * math.pi * self.radius

    def __str__(self):
        return f"Circle(radius={self.radius}, color='{self.color}')"
# Example usage:
circle = Circle(5, 'red')
print(circle)  # Output: Circle(radius=5, color='red')
print(f"Area: {circle.area()}")  # Output: Area: 78.53981633974483
print(f"Circumference: {circle.circumference()}")  # Output: Circumference: 31.41592653589793

# Define a Emplloyee class with Name, Role, Department and Salary attributes in constructor.
class Employee:
    def __init__(self, name, role, department, salary):
        self.name = name
        self.role = role
        self.department = department
        self.salary = salary

    def __str__(self):
        return f"Employee(Name='{self.name}', Role='{self.role}', Department='{self.department}', Salary={self.salary})"
# Example usage:
employee = Employee('Alice', 'Developer', 'IT', 70000)
print(employee)  # Output: Employee(Name='Alice', Role='Developer', Department='IT', Salary=70000)
print(f"Name: {employee.name}, Role: {employee.role}, Department: {employee.department}, Salary: {employee.salary}")

class Engimeer(Employee):
    def __init__(self, name, role, department, salary, specialization, age):
        super().__init__(name, role, department, salary)
        self.specialization = specialization
        self.age = age

    def __str__(self):
        return (f"Engineer(Name='{self.name}', Role='{self.role}', Department='{self.department}', "
                f"Salary={self.salary}, Specialization='{self.specialization}', Age={self.age})")
# Example usage:
engineer = Engimeer('Bob', 'Software Engineer', 'IT', 90000, 'Backend', 30)
print(engineer)  # Output: Engineer(Name='Bob', Role='Software Engineer', Department='IT', Salary=90000, Specialization='Backend, Age=30)
print(f"Name: {engineer.name}, Role: {engineer.role}, Department: {engineer.department}, Salary: {engineer.salary}, Specialization: {engineer.specialization}, Age: {engineer.age}")

# Create a class Order which store item and its price, use dunder method __gt__() to compare two orders based on their price.
class Order:
    def __init__(self, item, price):
        self.item = item
        self.price = price

    def __gt__(self, other): # dunder method to compare two orders
        return self.price > other.price

    def __str__(self):
        return f"Order(Item='{self.item}', Price={self.price})"
# Example usage:
order1 = Order('Laptop', 1200)
order2 = Order('Smartphone', 800)
print(order1)  # Output: Order(Item='Laptop', Price=1200)
print(order2)  # Output: Order(Item='Smartphone', Price=800)
print(f"Is order1 more expensive than order2? {order1 > order2}")  # Output: Is order1 more expensive than order2? True
print(f"Is order2 more expensive than order1? {order2 > order1}")  # Output: Is order2 more expensive than order1? False