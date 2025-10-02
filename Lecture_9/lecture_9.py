# Inheritance, Polymorphism in Python
# Inheritance: Mechanism by which a new class can inherit properties and methods from an existing class.
# Polymorphism: Ability to present the same interface for different data types.

# inheritance Example
# Type of Inheritance
# 1. Single Inheritance, one class inherits from another class
# 2. Multi-level Inheritance, a class inherits from a derived class, A class inherit B and B class inherit C
# 3. Hierarchical Inheritance, multiple classes inherit from a single class

# 1. Single Inheritance
class Car :
    def __init__(self, brand, model) :
        self.brand = brand
        self.model = model

    def display_info(self) :
        return f"Car Brand: {self.brand}, Model: {self.model}"

class TataCar(Car) :
    def __init__(self, brand, model, mileage) :
        super().__init__(brand, model) # super is used to call the parent class constructor
        self.mileage = mileage

    def display_info(self) :
        base_info = super().display_info()
        return f"{base_info}, Mileage: {self.mileage} km/l"

tataCar = TataCar("Tata", "Nexon", 17)
print(tataCar.display_info())

# 2. Multi-level Inheritance, a class inherits from a derived class, A class inherit B and B class inherit C
class Vehicle :
    def __init__(self, brand) :
        self.brand = brand

    def display_info(self) :
        return f"Vehicle Brand: {self.brand}"
class Car(Vehicle) :
    def __init__(self, brand, model) :
        super().__init__(brand)
        self.model = model

    def display_info(self) :
        base_info = super().display_info()
        return f"{base_info}, Model: {self.model}"
class TataCar(Car) :
    def __init__(self, brand, model, mileage) :
        super().__init__(brand, model)
        self.mileage = mileage

    def display_info(self) :
        base_info = super().display_info()
        return f"{base_info}, Mileage: {self.mileage} km/l"
tataCar = TataCar("Tata", "Nexon", 17)
print(tataCar.display_info())

# 3. Hierarchical Inheritance, multiple classes inherit from a single class
class Animal :
    def __init__(self, name) :
        self.name = name

    def speak(self) :
        raise NotImplementedError("Subclasses must implement this method")
class Dog(Animal) :
    def speak(self) :
        return f"{self.name} says Woof!"
class Cat(Animal) :
    def speak(self) :
        return f"{self.name} says Meow!"
dog = Dog("Buddy")
cat = Cat("Whiskers")
print(dog.speak())
print(cat.speak())

# class method in python
class Person:
    name = "Anonymous" # class variable

    def change_name(self, new_name): # class method
        self.name = new_name

    def change_class_name(self, new_name): # class method
        Person.name = new_name
        #self__class__.name = new_name

p1 = Person()
p1.change_name("Rahul kumar")
print(p1.name)
print(Person.name)
p1.change_class_name("John Doe")
print(p1.name)
print(Person.name)
