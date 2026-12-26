# ==================================================
# EXERCISE 1: WRITE STUDENT DATA TO JSON
# ==================================================

# Write a Python program that:
#
# 1. Imports the json module.
#
# 2. Creates a list of dictionaries containing
#    the following student information:
#
#    Name       Age       Marks
#    Anu        21        85
#    Rahul      22        90
#    Meera      20        78
#
# 3. Opens a file called students.json
#    in write mode.
#
# 4. Uses the with statement.
#
# 5. Uses json.dump() to save the entire list
#    into the JSON file.
#
# 6. Uses indent=4 for readable formatting.
#
# 7. Prints "Student data saved successfully."
#
# Concepts:
# json, json.dump(), lists, dictionaries,
# open(), with, indent
# ==================================================
import json
students = [
    {"name": "Anu", "age": 21, "marks": 85},
    {"name": "Rahul", "age": 22, "marks": 90},
    {"name": "Meera", "age": 20, "marks": 78}
]
with open("students.json", "w") as f:
    json.dump(students, f, indent=4)
print("Student data saved successfully.")


# ==================================================
# EXERCISE 2: READ STUDENT DATA FROM JSON
# ==================================================

# Write a Python program that:
#
# 1. Opens the students.json file created
#    in Exercise 1.
#
# 2. Uses read mode ("r") and the with statement.
#
# 3. Uses json.load() to read the JSON file
#    and stores the result in a variable.
#
# 4. Uses a for loop to access each student.
#
# 5. Displays each student's name, age and marks
#    using dictionary keys.
#
# 6. Prints the total number of students
#    using len().
#
# Expected Output:
#
# Name: Anu
# Age: 21
# Marks: 85
#
# Name: Rahul
# Age: 22
# Marks: 90
#
# Name: Meera
# Age: 20
# Marks: 78
#
# Total students: 3
#
# Concepts:
# json.load(), read mode, lists, dictionaries,
# for loop, dictionary keys, len(), f-strings
# ==================================================
with open("students.json", "r") as f:
    students = json.load(f)
for student in students:
    print(f"Name: {student['name']}")
    print(f"Age: {student['age']}")
    print(f"Marks: {student['marks']}")
    print()
print(f"Total students: {len(students)}")


# ==================================================
# EXERCISE 3: ADD A NEW STUDENT TO JSON
# ==================================================

# Write a Python program that:
#
# 1. Opens students.json in read mode.
#
# 2. Uses json.load() to retrieve the existing
#    list of student dictionaries.
#
# 3. Asks the user to enter:
#    - Name
#    - Age
#    - Marks
#
# 4. Converts age and marks into integers.
#
# 5. Creates a dictionary called new_student
#    using the entered values.
#
# 6. Uses append() to add the new dictionary
#    to the existing students list.
#
# 7. Opens students.json in write mode.
#
# 8. Uses json.dump() with indent=4 to save
#    the updated list.
#
# 9. Prints "New student added successfully."
#
# 10. Displays all student records and the
#     total number of students.
#
# Example Input:
# Enter name: Arun
# Enter age: 23
# Enter marks: 88
#
# Expected Output:
# New student added successfully.
#
# Name: Anu
# Age: 21
# Marks: 85
#
# Name: Rahul
# Age: 22
# Marks: 90
#
# Name: Meera
# Age: 20
# Marks: 78
#
# Name: Arun
# Age: 23
# Marks: 88
#
# Total students: 4
#
# Concepts:
# json.load(), json.dump(), append(),
# lists, dictionaries, user input, file handling
# ==================================================
with open("students.json", "r") as f:
    students = json.load(f)
name = input("Enter name: ")
age = int(input("Enter age: "))
marks = int(input("Enter marks: "))
new_student = {
    "name": name,
    "age": age,
    "marks": marks
}
students.append(new_student)
with open("students.json", "w") as f:
    json.dump(students, f, indent=4)
print("New student added successfully.")
for student in students:
    print(f"Name: {student['name']}")
    print(f"Age: {student['age']}")
    print(f"Marks: {student['marks']}")
    print()
print(f"Total students: {len(students)}")
