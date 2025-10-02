#WAP for pring ting the multiplication table of a given number using for loop.
num = int(input("Enter a number: "))
for i in range(1, 11):
    print(num, "x", i, "=", num * i)
#WAP to print all the even numbers from 1 to 100 using for loop and continue statement.
for i in range(1, 51):
    if i % 2 != 0:
        continue
    print(i)
#WAP to print the factorial of a given number using for loop and break statement.
num = int(input("Enter a number: "))
factorial = 1
for i in range(1, num + 1):
    factorial *= i
print("Factorial of", num, "is", factorial)
#WAP to print the Fibonacci series up to a given number using for loop and else statement.
num = int(input("Enter a number: "))
a, b = 0, 1
for _ in range(num):
    print(a, end=' ')
    a, b = b, a + b
else:
    print("\nFibonacci series ended")
#WAP to print the sum of all the numbers in a given list using for loop and pass statement.
numbers = [1, 2, 3, 4, 5]
total = 0
for num in numbers:
    total += num
print("Sum of all numbers in the list is", total)