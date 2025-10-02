#String imutable in python
#String are ***"immutable"***, meaning they cannot be changed after their creation.
#String are defined by having values between single quotes '', double quotes "", or triple quotes ''' '''

str1 = "Hello"
str2 = 'Bharat soni'
str3 = """This is String"""

# multi line string using escape sequence \n,\t
str4 = "This is String\nThis is String\nThis is String"

# String concatenation
str5 = str1 + " " + str2
print(str5)

# String length
print(len(str5))

# indexing & slicing
print(str5[0])  # first character
print(str5[-1])  # last character
print(str5[0:4])  # slicing
print(str5[0:10:2])  # slicing with step
print(str5[::-1])  # reverse string

# String methods
print(str5.upper())  # convert to uppercase
print(str5.lower())  # convert to lowercase
print(str5.title())  # convert to title case
print(str5.strip())  # remove leading and trailing whitespace
print(str5.replace("Bharat", "India"))  # replace substring
print(str5.split(" "))  # split string into list
print(str5.find("soni"))  # find substring index
print(str5.count("i"))  # count occurrences of substring
print(str5.startswith("Hello"))  # check if string starts with substring
print(str5.endswith("soni"))  # check if string ends with substring
print(str5.isalpha())  # check if all characters are alphabetic
print(str5.isdigit())  # check if all characters are digits
print(str5.isalnum())  # check if all characters are alphanumeric
print(str5.isspace())  # check if all characters are whitespace
print(str5.capitalize())  # capitalize first character
print(str5.center(50, '*'))  # center string with padding
print(str5.encode())  # encode string to bytes

#string function replace count find.
print(str5.replace("soni", "sharma"))  # replace substring
print(str5.count("i"))  # count occurrences of substring
print(str5.find("soni"))  # find substring index

# formatted string
name = "Bharat"
age = 24
height = 5.9
formatted_str1 = "My name is {}. I am {} years old and my height is {} feet.".format(name, age, height)
formatted_str2 = f"My name is {name}. I am {age} years old and my height is {height} feet."
print(formatted_str1)
print(formatted_str2)

# Conditional statements
a = 10
b = 20
if a > b:
    print("a is greater than b")
elif a < b:
    print("a is less than b")
else:
    print("a is equal to b")