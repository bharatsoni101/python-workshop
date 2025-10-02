#WAP for creating a file "Practice.txt" and write 5 lines of text into it. Then read the file and display the content on the screen.
# Finally, append 2 more lines to the file and display the updated content.
# Use with statement for file operations.

# Creating and writing to a file
with open('Practice.txt', 'w') as file:  # 'w' is for write mode
    file.write('This is line 1.\n')
    file.write('This is line 2.\n')
    file.write('This is line 3.\n')
    file.write('This is line 4.\n')
    file.write('This is line 5.\n')
# Reading and displaying the content of the file
with open('Practice.txt', 'r') as file:  # 'r' is for read mode
    content = file.read()
    print('Content of Practice.txt after writing 5 lines:')
    print(content)
# Appending 2 more lines to the file
with open('Practice.txt', 'a') as file:  # 'a' is for append mode
    file.write('This is line 6.\n')
    file.write('This is line 7.\n')
# Reading and displaying the updated content of the file
with open('Practice.txt', 'r') as file:  # 'r' is for read mode
    updated_content = file.read()
    print('Updated content of Practice.txt after appending 2 more lines:')
    print(updated_content)
# End of the program
# Note: The file "Practice.txt" will be created in the current working directory of the script.

# seach a word in a file and display the line number and the line containing the word.

def check_word_in_file(word_to_search, file_name):
    with open(file_name, 'r') as file:
        lines = file.readlines()
        found = False
        for line_number, line in enumerate(lines, start=1):
            if word_to_search in line:
                print(f'Word "{word_to_search}" found in line {line_number}: {line.strip()}')
                found = True
            if not found:
                print(f'Word "{word_to_search}" not found in the file.')

word_to_search = input("Enter the word to search: ")
file_name = 'Practice.txt'
# calling the function
check_word_in_file(word_to_search, file_name)

# End of the program

# WAP for find in which line a word is not present in a file.
def find_lines_without_word(word_to_search, file_name):
    with open(file_name, 'r') as file:
        lines = file.readlines()
        found = False
        for line_number, line in enumerate(lines, start=1):
            if word_to_search not in line:
                print(f'Word "{word_to_search}" not found in line {line_number}: {line.strip()}')
                found = True
        if not found:
            print(f'Word "{word_to_search}" is present in all lines of the file.')
word_to_search = input("Enter the word to search for absence: ")
file_name = 'Practice.txt'
# calling the function
find_lines_without_word(word_to_search, file_name)
# End of the program