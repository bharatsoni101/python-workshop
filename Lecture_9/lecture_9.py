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

    def display_info(self) :# method overriding, same method name in child class as in parent class:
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

# Polymorphism Example: operator Overloading
# 1. Operator Overloading: Ability to define custom behavior for operators based on the operands
print (10+20) #30
print ("Bharat"+" "+"Soni") #Bharat Soni
print ([10,20]+[30,40]) #merges two lists [10, 20, 30, 40]

#complex number addition using operator overloading
class ComplexNumber :
    def __init__(self, real, imag) :
        self.real = real
        self.imag = imag

    def __add__(self, num2) : #overloading + operator, dunder method are special methods in python, denoted by double underscores before and after the method name
        return ComplexNumber(self.real + num2.real, self.imag + num2.imag)

    def __sub__(self, num2):
        return ComplexNumber(self.real - num2.real, self.imag - num2.imag)

    def __mul__(self, num2):
        real_part = self.real * num2.real - self.imag * num2.imag
        imag_part = self.real * num2.imag + self.imag * num2.real
        return ComplexNumber(real_part, imag_part)

    def __mod__(self, num2):
        return ComplexNumber(self.real % num2.real, self.imag % num2.imag)


    def __str__(self) : #to print the complex number in a+bi format
        return f"{self.real} + {self.imag}i"

c1 = ComplexNumber(8, 6)
c2 = ComplexNumber(4, 5)
c3 = c1 + c2 #calls __add__ method
print(c3) #8+4=12, 6+5=11 => 12 + 11i
c4 = c1 - c2 #calls __sub__ method
print(c4) #8-4=4, 6-5=1 => 4 + 1i
c5 = c1 * c2 #calls __mul__ method
print(c5) #8*4 - 6*5 = 2, 8*5 + 6*4 = 62 => 2 + 62i
c6 = c1 % c2 #calls __mod__ method
print(c6) #8%4=0, 6%5=1 => 0 + 1i

