#Dictionary and set in python
#Dictionary is a collection which is ***"unordered"***, changeable and indexed. In Python dictionaries are written with curly brackets, and they have keys and values.
#Disctionary don't allow duplicate keys.
#Set is a collection which is unordered and unindexed. In Python sets are written with curly brackets.

#Creating a dictionary
my_dict = {"name": "John", "age": 30, "city": "New York"}
print(my_dict)
#Accessing a value in a dictionary
print(my_dict["name"])
#Adding a new key-value pair to a dictionary
my_dict["job"] = "Engineer"
print(my_dict)
#Removing a key-value pair from a dictionary
del my_dict["age"]
print(my_dict)
#Looping through a dictionary
for key, value in my_dict.items():
    print(key, value)

#list and tuple in Dictionary
my_dict2 = {"name": "Alice", "age": 25, "hobbies": ["reading", "traveling", "swimming"], "address": ("123 Main St", "New York", "NY")}
print(type(my_dict2))
print(my_dict2)
print(my_dict2["hobbies"][1]) #Accessing the second hobby
my_dict2["hobbies"].append("painting") #Adding a new hobby
print(my_dict2)
my_dict2["hobbies"].remove("reading") #Removing a hobby
print(my_dict2)
#Looping through the hobbies
for hobby in my_dict2["hobbies"]:
    print(hobby)

#empty dictionary
empty_dict = {}
print(type(empty_dict))
print(empty_dict)
#adding key-value pairs to an empty dictionary
empty_dict["name"] = "Bob"
empty_dict["age"] = 28
print(empty_dict)

#nested dictionary
nested_dict = {
    "person1": {"name": "John", "age": 30},
    "person2": {"name": "Alice", "age": 25}
}
print(nested_dict)
print(nested_dict["person1"]["name"]) #Accessing the name of person1
#Looping through a nested dictionary
for person, info in nested_dict.items():
    print(person)
    for key, value in info.items():
        print(f"  {key}: {value}")

#Dictionary methods
print(my_dict2.keys()) #Returns a list of all the keys in the dictionary
print(my_dict2.values()) #Returns a list of all the values in the dictionary
print(my_dict2.items()) #Returns a list of all the key-value pairs in the dictionary
print(my_dict2.get("name")) #Returns the value of the specified key
print(my_dict2.pop("age")) #Removes the specified key and returns its value
print(my_dict2)
my_dict2.update({"city": "New York"}) #Updates the dictionary with the specified key-value pair
print(my_dict2)
my_dict2.clear() #Removes all the key-value pairs from the dictionary
print(my_dict2)
#copying a dictionary
my_dict3 = my_dict.copy()
print(my_dict3)
#update a dictionary
my_dict3.update({"country": "USA"})
print(my_dict3)

#get method vs accessing a value directly
print(my_dict.get("name")) #Returns the value of the specified key
print(my_dict.get("age", "Not Found")) #Returns "Not Found" if the key is not found
#print(my_dict["age"]) #Raises a KeyError if the key is not found


#****************Set in Python****************
#set is a collection which is "unordered and unindexed". In Python sets are written with curly brackets.
#Sets are used to store multiple items in a single variable.
#Sets are unordered, so you cannot access items using an index.
#Sets are unchangeable, but you can add new items to a set.
#Sets do not allow duplicate values.

#Creating a set
my_set = {"apple", "banana", "cherry"}
print(my_set)
print(type(my_set))
#Accessing items in a set (you cannot access items using an index)
for item in my_set:
    print(item)
#Adding an item to a set
my_set.add("orange")
print(my_set)
#length of a set
print(len(my_set))

#empty set
empty_set = set()
print(type(empty_set))
print(empty_set)
#adding items to an empty set
empty_set.add("item1")
empty_set.add("item2")
print(empty_set)

#set methods
print(my_set)
my_set.remove("banana") #Removes the specified item
print(my_set)
my_set.discard("grape") #Removes the specified item (does not raise an error if the item is not found)
print(my_set)
my_set.pop() #Removes and returns a random item
print(my_set)
my_set.clear() #Removes all items from the set
print(my_set)

#union and intersection of sets
set1 = {"a", "b", "c"}
set2 = {"b", "c", "d"}
#union
set3 = set1.union(set2)
print(set3)
#intersection
set4 = set1.intersection(set2)
print(set4)
#difference
set5 = set1.difference(set2)
print(set5)
#symmetric difference
set6 = set1.symmetric_difference(set2)
print(set6)