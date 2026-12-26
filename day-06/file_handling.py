# ==================================================
# EXERCISE 1: CREATE A STUDENT INFORMATION FILE
# ==================================================

# Write a Python program that:
#
# 1. Asks the user to enter their name.
# 2. Asks the user to enter their age.
# 3. Asks the user to enter their course.
# 4. Opens a file called student_info.txt
#    using write mode.
# 5. Writes the name, age and course into the file
#    on separate lines.
# 6. Uses the with statement to manage the file.
# 7. Prints "Student information saved successfully."
#
# Example Input:
# Enter name: Fathima
# Enter age: 21
# Enter course: BTech CSE
#
# Expected Terminal Output:
# Student information saved successfully.
#
# Expected Content of student_info.txt:
# Name: Fathima
# Age: 21
# Course: BTech CSE
#
# Concepts:
# open(), with, write(), file modes, f-strings, \n
# ==================================================

name=input("enter your name:")
age=int(input("enter your age:"))
course=input("enter your course:")

with open("student_info.txt","w") as f:
    f.write(f"NAME:{name}\n")
    f.write(f"AGE:{age}\n")
    f.write(f"COURSE:{course}\n")
print("student information saved successfully")



# ==================================================
# EXERCISE 2: READ STUDENT INFORMATION
# ==================================================

# Write a Python program that:
#
# 1. Opens the student_info.txt file created
#    in Exercise 1.
# 2. Uses read mode ("r").
# 3. Uses the with statement.
# 4. Reads the entire file using read().
# 5. Stores the contents in a variable.
# 6. Prints "Student Information:"
# 7. Prints the contents of the file.
#
# Expected Output:
#
# Student Information:
# Name: Anu
# Age: 21
# Course: BTech CSE
#
# Concepts:
# open(), with, read(), read mode
# ==================================================


with open("student_info.txt","r") as f:
    content=f.read()
    print(f"student information:\n{content}")
print("end of the file")

# ==================================================
# EXERCISE 3: APPEND STUDENT INFORMATION
# ==================================================

# Write a Python program that:
#
# 1. Asks the user to enter their college name.
# 2. Asks the user to enter their semester.
# 3. Opens student_info.txt in append mode ("a").
# 4. Adds the college name and semester to the file
#    without deleting the existing information.
# 5. Prints "Additional information saved."
# 6. Opens the same file in read mode.
# 7. Displays the complete updated information.
#
# Expected Input:
# Enter college: ABC College
# Enter semester: 8
#
# Expected File Content:
# Name: Anu
# Age: 21
# Course: BTech CSE
# College: ABC College
# Semester: 8
#
# Concepts:
# append mode, write(), read(), with, f-strings
# ==================================================

college = input("Enter college name: ")
semester = int(input("Enter semester: "))
with open("student_info.txt", "a") as f:
    f.write(f"College: {college}\n")
    f.write(f"Semester: {semester}\n")
print("Additional information saved.")
with open("student_info.txt", "r") as f:
    content = f.read()
    print(content)


    # ==================================================
# EXERCISE 4: SAFE FILE READER
# ==================================================

# Write a Python program that:
#
# 1. Asks the user to enter a filename.
# 2. Uses a try block to open the file in read mode.
# 3. Uses the with statement.
# 4. Reads and displays the file contents.
# 5. Handles FileNotFoundError if the file
#    does not exist.
# 6. Displays a friendly error message.
# 7. Uses finally to print "File operation completed."
#
# Expected Output 1:
# Enter filename: student_info.txt
# Name: Anu
# Age: 21
# Course: BTech CSE
# College: ABC College
# Semester: 8
# File operation completed.
#
# Expected Output 2:
# Enter filename: missing.txt
# File not found. Please check the filename.
# File operation completed.
#
# Concepts:
# try, except, finally, FileNotFoundError,
# open(), read(), with
# ==================================================
try:
    file_name=input("enter the file name:")
    with open(file_name,"r") as f:
        content = f.read()
        print(f"content of {file_name}:\n{content}")
except FileNotFoundError:
    print("file does not exists")
finally:
    print("file operation completed")