#Function in Python
# built-in Functions and User Defined Functions
#User Defined Function

def greet(name):
    return f"Hello, {name}!"
print(greet("Bharat Soni"))
#Lambda Function
add = lambda x, y: x + y
print(add(5, 3))
#Map Function
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x**2, numbers))
print(squared)
#Filter Function
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(even_numbers)
#Reduce Function
from functools import reduce
product = reduce(lambda x, y: x * y, numbers) # 1*2*3*4*5 = 120
print(product)
#default Arguments
def power(base, exponent=2):
    return base ** exponent
print(power(3))      # 3^2 = 9
print(power(2, 3))   # 2^3 = 8
#Variable-length Arguments
def sum_all(*args):
    return sum(args)

# Built-in Functions
print(len("Hello, World!"))  # Length of a string
print(max(1, 5, 3, 9, 2))     # Maximum value
print(min(1, 5, 3, 9, 2))     # Minimum value
print(sum([1, 2, 3, 4, 5])) # Sum of a list

print(sorted([5, 2, 9, 1, 5, 6])) # Sorted list
print(reversed([1, 2, 3, 4, 5])) # Reversed list
print(type(42))                # Type of an object
print(isinstance(42, int))     # Check instance type
print(range(5))                # Range of numbers from 0 to 4
print(enumerate(['a', 'b', 'c'])) # Enumerate a list
print(zip([1, 2, 3], ['a', 'b', 'c'])) # Zip two lists together
print(all([True, True, False])) # Check if all are True
print(any([True, False, False])) # Check if any is True
print(chr(65))                 # Character from ASCII value
print(ord('A'))                # ASCII value from character
print(bin(10))                 # Binary representation
print(oct(10))                 # Octal representation
print(hex(255))                # Hexadecimal representation
print(abs(-42))                # Absolute value
print(round(3.14159, 2))       # Round to 2 decimal places
print(divmod(10, 3))           # Quotient and remainder
print(pow(2, 3))               # Power function
print(id(42))                  # Unique identifier
print(help(len))               # Help on a function
print(dir([]))                 # List attributes and methods