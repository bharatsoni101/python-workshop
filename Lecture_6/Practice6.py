#WAP for convert INR to USD, EUR, GBP, JPY, AUD
def convert_currency(inr, currency):
    rates = {
        'USD': 0.012,
        'EUR': 0.011,
        'GBP': 0.0095,
        'JPY': 1.6,
        'AUD': 0.018
    }

    if currency in rates:
        return inr * rates[currency]
    else:
        return "Currency not supported"
print(convert_currency(1000, 'USD'))  # Convert 1000 INR to USD
print(convert_currency(1000, 'EUR'))  # Convert 1000 INR to EUR
print(convert_currency(1000, 'GBP'))  # Convert 1000 INR to GBP
print(convert_currency(1000, 'JPY'))  # Convert 1000 INR to JPY
print(convert_currency(1000, 'AUD'))  # Convert 1000 INR to AUD
print(convert_currency(1000, 'CAD'))  # Currency not supported

#WAP for calculate simple interest and compound interest
def simple_interest(principal, rate, time):
    return (principal * rate * time) / 100
def compound_interest(principal, rate, time, n):
    return principal * (1 + rate / (n * 100))**(n * time) - principal
print(simple_interest(1000, 5, 2))  # Simple Interest for 1000 INR, 5% rate, 2 years
print(compound_interest(1000, 5, 2, 4))  # Compound Interest for 1000 INR, 5% rate, 2 years, compounded quarterly

#WAP for print all element of list in sinle line
def print_list_elements(lst):
    for element in lst:
        print(element, end=' ')
    print()  # for newline after printing all elements
print_list_elements([1, 2, 3, 4, 5])
print_list_elements(['a', 'b', 'c', 'd', 'e'])
print_list_elements([10, 20, 30, 40, 50])
print_list_elements(['Python', 'is', 'fun'])
print_list_elements([True, False, True, False])
print_list_elements([])  # Edge case: empty list

#recursion function to calculate factorial of a number
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)
print(factorial(5))  # 5! = 120
print(factorial(0))  # 0! = 1
print(factorial(1))  # 1! = 1
print(factorial(6))  # 6! = 720
print(factorial(10)) # 10! = 3628800