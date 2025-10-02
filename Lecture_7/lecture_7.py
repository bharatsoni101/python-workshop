#File I/O in Python
# Text File example : .txt . csv .json .xml .docx .log
# Binary File example : .bin .dat .exe
#all mode and meaning
# 'r' - Read mode (default) - Opens a file for reading, error if the file does not exist and cursor is at the beginning
# 'w' - Write mode - Opens a file for writing, creates the file if it does not exist, truncates the file if it exists and cursor is at the beginning
# 'a' - Append mode - Opens a file for appending, creates the file if it does not exist and cursor is at the end
# 'b' - Binary mode - Used with other modes to handle binary files (e.g., 'rb', 'wb') and cursor is at the beginning
# 't' - Text mode (default) - Used with other modes to handle text files (e.g., 'rt', 'wt') and cursor is at the beginning
# '+' - Update mode - Opens a file for reading and writing (e.g., 'r+', 'w+') and cursor is at the beginning
# 'x' - Exclusive creation - Creates a new file and open it for writing, returns an error if the file exists and cursor is at the beginning
# conbination of modes are also possible like 'rb', 'w+', 'a+', etc.
# 'rb' - Read binary mode and cursor is at the beginning
# 'wb' - Write binary mode and cursor is at the beginning
# 'ab' - Append binary mode and cursor is at the end
# 'r+' - Read and write mode and cursor is at the beginning and No truncates the file if it exists
# 'w+' - Write and read mode and cursor is at the beginning and truncates the file if it exists
# 'a+' - Append and read mode and cursor is at the end and No truncates the file if it exists


# Reading from a file
# Open a file in read mode
file = open('example.txt', 'r') # 'r' is for read mode, #if file is not in same directory then provide full path
# Reading a line from the file
line = file.readline()
print(line)
print(type(line)) #line is string
# Reading multiple lines from the file
lines = file.readlines()
print(lines)
print(type(lines)) #lines is list of strings
# Read the content of the file
content = file.read()
print(content)
print(type(content)) #content is string
# Close the file
file.close()

# Writing to a file
# Open a file in write mode
file = open('example2.txt', 'w') # 'w' is for write mode, #if file is not in same directory then provide full path
# Writing a line to the file
file.write('New content, it will replace all existing content\n')
file.close()

# Appending to a file
# Open a file in append mode
file = open('example2.txt', 'a') # 'a' is for append mode, #if file is not in same directory then provide full path
# Appending a line to the file
file.write('Appended content\n')
file.close()

#with statement
# Reading from a file using with statement
with open('example.txt', 'r') as file: # 'r' is for read mode, #if file is not in same directory then provide full path
    content = file.read()
    print(content)
# No need to explicitly close the file, it's done automatically

# remove file
import os
if os.path.exists('example2.txt'):
    os.remove('example2.txt')
    print("File removed")
else:
    print("File does not exist")
# check if file exists