# object oriented programming in python
# class is a blueprint for creating objects
# an object is an instance of a class

class Dog:
    # class attribute
    species = "Canis familiaris"

    # example of default constructor
    def __int__(self):
        pass # default constructor does nothing
    """The pass statement in Python is a null operation; it does nothing when executed. 
    Its primary purpose is to serve as a placeholder where a statement is syntactically 
    required but no code needs to be executed immediately."""

    # initializer / instance attributes
    # __init__ method always runs when the object is created
    # if we don't define __init__, python will create one for us
    # self refers to the curent instance of the class
    # parameterized constructor
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # instance method
    def description(self):
        return f"{self.name} is {self.age} years old"

    # another instance method
    def speak(self, sound):
        return f"{self.name} says {sound}"
# instantiate the Dog object
mikey = Dog("Mikey", 6)
#print type of mikey
print(type(mikey))  # Output: <class '__main__.Dog'>
# call our instance methods
print(mikey.description())  # Output: Mikey is 6 years old
print(mikey.speak("Woof Woof"))  # Output: Mikey says Woof Woof
print(f"{mikey.name} is a {mikey.species}")  # Output: Mikey is a Canis familiaris

#object attributes and class attributes
# object attributes are specific to each object
# class attributes are shared by all instances of the class
# we can access class attributes using the class name or the object name
# if class and object have same attribute name, ***"object attribute will override class attribute"***

print( Dog.species ) # Output: Canis familiaris
#Dog.description() # This will raise an error because description() is an instance method and needs an instance to be called

#static method
# static method is a method that belongs to the class rather than the object of the class
# static method can be called using the class name or the object name
# static method does not take self or cls as first parameter
# static method is defined using @staticmethod decorator
class Math:
    @staticmethod # decorator to define static method
    def add(x, y):
        return x + y

    @staticmethod
    def multiply(x, y):
        return x * y
print(Math.add(5, 10))  # Output: 15
print(Math.multiply(5, 10))  # Output: 50
math = Math() # static methods can also be called using the object
print(math.add(5, 10))  # Output: 15
print(math.multiply(5, 10))  # Output: 50