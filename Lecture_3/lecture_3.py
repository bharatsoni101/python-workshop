#List in python are similar to arrays in other programming languages.
#List are ***"mutable"***, meaning they can be changed after their creation.
#List can contain elements of different data types.
#List are ordered, meaning the elements have a defined order, and that order will not change unless you explicitly change it.
#List are defined by having values between square brackets [].
#List can be created using the list() constructor or by using square brackets [].

#Creating a list
my_list = [1, 2, 3, 4, 5]
print("My list:", my_list)
another_list = list((6, 7, 8, 9, 10))
print("Another list:", another_list)
print(type(another_list))

#list can contain elements of different data types
mixed_list = [1, "two", 3.0, True, None]
print("Mixed list:", mixed_list)

#Accessing elements in a list
print("First element of my_list:", my_list[0])
print("Last element of my_list:", my_list[-1])
print("Elements from index 1 to 3 in my_list:", my_list[1:4])

#Modifying elements in a list
my_list[0] = 10
print("Modified my_list:", my_list)

#list slicing
print("Slicing my_list from index 1 to 3:", my_list[1:4])
print("Slicing my_list from start to index 3:", my_list[:4])
print("Slicing my_list from index 2 to end:", my_list[2:])
print("Slicing my_list with step 2:", my_list[::2])

#list methods
my_list.append(6)
print("After appending 6 to my_list:", my_list)
my_list.insert(0, 0)
print("After inserting 0 at index 0 in my_list:", my_list)
my_list.remove(3)
print("After removing 3 from my_list:", my_list)
popped_element = my_list.pop()
print("After popping last element from my_list:", my_list)
print("Popped element:", popped_element)
my_list.sort() #sort the list in ascending order
print("After sorting my_list:", my_list)
my_list.reverse() #reverse the list
print("After reversing my_list:", my_list)
print("Length of my_list:", len(my_list))

#tuples are similar to lists, but they are ***"immutable"***, meaning they cannot be changed after their creation.
#Tuples are defined by having values between parentheses ().
#Tuples can contain elements of different data types.
#Tuples are ordered, meaning the elements have a defined order, and that order will not change unless you explicitly change it.
#Tuples can be created using the tuple() constructor or by using parentheses ().
#Creating a tuple
my_tuple = (1, 2, 3, 4, 5)
print("My tuple:", my_tuple)
another_tuple = tuple((6, 7, 8, 9, 10))
print("Another tuple:", another_tuple)
print(type(another_tuple))

#tuple index and count methods
print("Index of 3 in my_tuple:", my_tuple.index(3))
print("Count of 2 in my_tuple:", my_tuple.count(2))