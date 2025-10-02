#2 type of conversion  in python
#1. Conversion. python will do automatically
#2. Type Casting. programer do it manually.

#1. Conversion. python will do automatically
a=2
b=3.3
sum = a+b
print("sum = ", sum)
print("type of sum = ", type(sum))

#2. Type Casting. programer do it manually.
"""
a="2"
b=3.3
sum = a+b  # TypeError: can only concatenate str (not "float") to s
print("sum = ", sum) 
"""
# to slve this error we have to do type casting
#a=int("2") # converting string to integer
a=float("2") # converting string to integer
sum = a+b
print("sum = ", sum)
print("type of sum = ", type(sum))

# another example
x=1.35
x=str(x) # converting float to string
print("type of x = ", type(x))