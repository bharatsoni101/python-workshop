#WAP to ask user to enter 3 movies name and store them in a list and print them one by one using loop.
movies = []
for i in range(3):
    movie = input("Enter movie name: ")
    movies.append(movie)
print("Movies you entered are:")
for movie in movies:
    print(movie)

#WAP to check if hiven list is palindrome or not.
def is_palindrome(lst):
    return lst == lst[::-1]
test_list = [1, 2, 3, 2, 1]
if is_palindrome(test_list):
    print("The list is a palindrome.")
else:
    print("The list is not a palindrome.")