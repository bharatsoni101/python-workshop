#loops in python
#while loop
i = 1
while i <= 10:
    print(i)
    i += 1
print("While loop ended")
#for loop
for j in range(1, 11):
    print(j)
print("For loop ended")
#nested loop
for i in range(1, 6):
    for j in range(1, 6):
        print(i, j)
print("Nested loop ended")
#break statement
for i in range(1, 11):
    if i == 5:
        break
    print(i)
print("Break statement ended")
#continue statement
for i in range(1, 11):
    if i == 5:
        continue
    print(i)
print("Continue statement ended")
#pass statement
for i in range(1, 11):
    if i == 5:
        pass
    print(i)
print("Pass statement ended")
#else statement with loop
for i in range(1, 11):
    print(i)
else:  # optional  and executed when the loop is not terminated by a break statement
    print("Loop ended normally")
#looping through a list
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)
print("Looping through list ended")
#looping through a dictionary
person = {"name": "John", "age": 30, "city": "New York"}
for key, value in person.items():
    print(key, value)
print("Looping through dictionary ended")
#looping through a string
for char in "Hello":
    print(char)
print("Looping through string ended")
#using range() function
for i in range(0, 21, 2):
    print(i)
print("Using range() function ended")
#using enumerate() function
fruits = ["apple", "banana", "cherry"]
for index, fruit in enumerate(fruits):
    print(index, fruit)
print("Using enumerate() function ended")
#using zip() function
names = ["John", "Jane", "Doe"]
ages = [30, 25, 22]
for name, age in zip(names, ages):
    print(name, age)
print("Using zip() function ended")
#list comprehension
squares = [x**2 for x in range(1, 11)]
print(squares)
print("List comprehension ended")
#dictionary comprehension
squares_dict = {x: x**2 for x in range(1, 11)}
print(squares_dict)
print("Dictionary comprehension ended")
#set comprehension
squares_set = {x**2 for x in range(1, 11)}
print(squares_set)
print("Set comprehension ended")