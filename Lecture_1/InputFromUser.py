"""name = input("Enter your name: ")
print("Hello, " + name + "!")

age = input("Enter your age: ")
print("You are " + age + " years old.")
"""

# Example: Taking input from the user are always string
val = input("Enter some value: ")
print("You entered: " + val)
print("Type of value is: ", type(val))
# If you want to treat the input as a number, you need to convert it
num = int(val)  # Convert string to integer
print("After converting to integer, type of num is: ", type(num))
print("num + 10 = ", num + 10)  # Now you can perform arithmetic operations
#-------------or you can do it in one line
num2 = int(input("Enter another number: "))
print("Type of value is: ", type(num2))