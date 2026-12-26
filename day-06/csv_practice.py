# ==================================================
# EXERCISE 1: STUDENT MARKS CSV
# ==================================================

# Write a Python program that:
#
# 1. Imports the csv module.
#
# 2. Creates a list of dictionaries containing
#    the following student information:
#
#    Name       Age       Marks
#    Anu        21        85
#    Rahul      22        90
#    Meera      20        78
#
# 3. Opens a file called student_marks.csv
#    in write mode.
#
# 4. Uses newline="" to prevent extra blank rows.
#
# 5. Uses csv.DictWriter() with the column names:
#    name, age, marks.
#
# 6. Writes the column headings.
#
# 7. Writes all three student records.
#
# 8. Prints "Student marks saved successfully."
#
# Expected CSV File Content:
# name,age,marks
# Anu,21,85
# Rahul,22,90
# Meera,20,78
#
# Concepts:
# csv, dictionaries, lists, DictWriter,
# fieldnames, writeheader(), writerows()
# ==================================================

import csv
students = [
    {"name": "Anu", "age": 21, "marks": 85},
    {"name": "Rahul", "age": 22, "marks": 90},
    {"name": "Meera", "age": 20, "marks": 78}
]
with open("student_marks.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["name", "age", "marks"])
    writer.writeheader()
    writer.writerows(students)
print("Student marks saved successfully.")


# ==================================================
# EXERCISE 2: READ STUDENT MARKS CSV
# ==================================================

# Write a Python program that:
#
# 1. Opens the student_marks.csv file created
#    in Exercise 1.
#
# 2. Uses read mode ("r") and newline="".
#
# 3. Uses csv.DictReader() to read the file.
#
# 4. Uses a for loop to access each student record.
#
# 5. Accesses the name, age and marks using
#    dictionary keys.
#
# 6. Displays each student's information in
#    a readable format.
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
# Concepts:
# csv.DictReader(), read mode, for loop,
# dictionaries, dictionary keys, f-strings
# ==================================================

import csv
with open("student_marks.csv", "r", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(f"Name: {row['name']}")
        print(f"Age: {row['age']}")
        print(f"Marks: {row['marks']}")
        print()

        # ==================================================
# EXERCISE 3: CALCULATE AVERAGE STUDENT MARKS
# ==================================================

# Write a Python program that:
#
# 1. Opens student_marks.csv in read mode.
#
# 2. Uses csv.DictReader() to read the file.
#
# 3. Initializes two variables:
#    total = 0
#    count = 0
#
# 4. Loops through each student record.
#
# 5. Converts each student's marks into an integer.
#
# 6. Adds the marks to total.
#
# 7. Increases count by 1 for each student.
#
# 8. Calculates the average marks after the loop.
#
# 9. Displays the total number of students,
#    total marks and average marks.
#
# 10. Displays the average to two decimal places.
#
# Expected Output:
# Total students: 3
# Total marks: 253
# Average marks: 84.33
#
# Concepts:
# csv.DictReader(), loops, int(), arithmetic,
# counters, accumulators, f-strings
# ==================================================

total = 0
count = 0
with open("student_marks.csv", "r", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        marks = int(row["marks"])
        total += marks
        count += 1
average = total / count
print(f"Total students: {count}")
print(f"Total marks: {total}")
print(f"Average marks: {average:.2f}")


# ==================================================
# EXERCISE 4: APPEND A NEW STUDENT TO CSV
# ==================================================

# Write a Python program that:
#
# 1. Asks the user to enter a student's name.
#
# 2. Asks the user to enter their age.
#
# 3. Asks the user to enter their marks.
#
# 4. Creates a dictionary using these values.
#
# 5. Opens student_marks.csv in append mode ("a")
#    with newline="".
#
# 6. Uses csv.DictWriter() with the fieldnames
#    name, age and marks.
#
# 7. Uses writerow() to add the new student.
#
# 8. Prints "New student added successfully."
#
# 9. Opens the file in read mode and displays
#    all student records using csv.DictReader().
#
# Example Input:
# Enter name: Arun
# Enter age: 23
# Enter marks: 88
#
# Expected CSV File Content:
# name,age,marks
# Anu,21,85
# Rahul,22,90
# Meera,20,78
# Arun,23,88
#
# Concepts:
# append mode, DictWriter(), writerow(),
# DictReader(), dictionaries, user input
# ==================================================

name = input("Enter name: ")
age = int(input("Enter age: "))
marks = int(input("Enter marks: "))
new_student = {
    "name": name,
    "age": age,
    "marks": marks
}
with open("student_marks.csv", "a", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["name", "age", "marks"])
    writer.writerow(new_student)
print("New student added successfully.")
with open("student_marks.csv", "r", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(f"Name: {row['name']}")
        print(f"Age: {row['age']}")
        print(f"Marks: {row['marks']}")
        print()
        