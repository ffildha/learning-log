# ---------------------------------------------------------
# Question 1: Shopping Bill Calculator
# ---------------------------------------------------------

# 1. Create a function calculate_bill(price, quantity).

# 2. Calculate the total price:
#    total = price * quantity

# 3. Apply a discount based on the total:
#    - 5000 or above: 20% discount
#    - 2000 or above: 10% discount
#    - Below 2000: No discount

# 4. Calculate and return the final amount after discount.

# 5. Outside the function, ask the user to enter:
#    - Product price
#    - Quantity

# 6. Call the function and print the final bill.

# Test Case 1:
# Enter price: 1200
# Enter quantity: 5
# Final bill: 4800.0

# Test Case 2:
# Enter price: 1000
# Enter quantity: 3
# Final bill: 2700.0

# Test Case 3:
# Enter price: 500
# Enter quantity: 2
# Final bill: 1000.0

# ---------------------------------------------------------
# Write your code below
# ---------------------------------------------------------

def calculate_bill(price, quantity):
    total = price * quantity
    if total >= 5000:
        discount = total * 20 / 100
    elif total >= 2000:
        discount = total * 10 / 100
    else:
        discount = 0
    final_amount = total - discount
    return final_amount
price = float(input("Enter price: "))
quantity = int(input("Enter quantity: "))
result = calculate_bill(price, quantity)
print("Final bill:", result)



# ---------------------------------------------------------
# Question 2: Student Marks Analyzer
# ---------------------------------------------------------

# Given list:
# marks = [85, 32, 76, 45, 92, 28, 67, 39, 88, 55]

# 1. Create a function analyze_marks(marks).

# 2. Calculate the following:
#    - Total number of students
#    - Total marks
#    - Average marks
#    - Highest mark
#    - Lowest mark

# 3. Use a list comprehension to create a list
#    of students' marks that are 40 or above.

# 4. Use another list comprehension to create a list
#    of students' marks that are below 40.

# 5. Calculate the number of passed and failed students.

# 6. Calculate the pass percentage.

# 7. Display all the results.

# Expected output:

# Total students: 10
# Total marks: 607
# Average marks: 60.7
# Highest mark: 92
# Lowest mark: 28
# Passed marks: [85, 76, 45, 92, 67, 88, 55]
# Failed marks: [32, 28, 39]
# Passed students: 7
# Failed students: 3
# Pass percentage: 70.0%

# ---------------------------------------------------------
# Write your code below
# ---------------------------------------------------------

# ---------------------------------------------------------
# Question 2: Student Marks Analyzer
# ---------------------------------------------------------

def analyze_marks(marks):
    total_students = len(marks)
    total_marks = sum(marks)
    average_marks = total_marks / total_students
    highest_mark = max(marks)
    lowest_mark = min(marks)
    passed_marks = [m for m in marks if m >= 40]
    failed_marks = [m for m in marks if m < 40]
    passed_students = len(passed_marks)
    failed_students = len(failed_marks)
    pass_percentage = (passed_students / total_students) * 100
    print("Total students:", total_students)
    print("Total marks:", total_marks)
    print("Average marks:", average_marks)
    print("Highest mark:", highest_mark)
    print("Lowest mark:", lowest_mark)
    print("Passed marks:", passed_marks)
    print("Failed marks:", failed_marks)
    print("Passed students:", passed_students)
    print("Failed students:", failed_students)
    print(f"Pass percentage: {pass_percentage}%")
marks = [85, 32, 76, 45, 92, 28, 67, 39, 88, 55]
analyze_marks(marks)



# ---------------------------------------------------------
# Question 3: Word Frequency Analyzer
# ---------------------------------------------------------

# 1. Create a function analyze_text(text).

# 2. Convert the text into lowercase using lower().

# 3. Split the text into words using split().

# 4. Create an empty dictionary called frequency.

# 5. Use a for loop to count how many times
#    each word appears in the text.

# 6. Display:
#    - Total number of words
#    - Number of unique words
#    - Frequency of each word
#    - Most frequently occurring word

# 7. Outside the function, ask the user to enter text.

# 8. Call the function.

# Test Case:

# Enter text: Python is easy and Python is powerful

# Expected output:

# Total words: 7
# Unique words: 5
# Word frequency:
# python: 2
# is: 2
# easy: 1
# and: 1
# powerful: 1
# Most frequent word: python

# If multiple words have the highest frequency,
# displaying the first one is acceptable.

# Assume the input contains words separated by spaces
# and does not contain punctuation.

# ---------------------------------------------------------
# Write your code below
# ---------------------------------------------------------



# ---------------------------------------------------------
# Question 3: Word Frequency Analyzer
# ---------------------------------------------------------

def analyze_text(text):
    words = text.lower().split()
    frequency = {}
    for word in words:
        if word in frequency:
            frequency[word] += 1
        else:
            frequency[word] = 1
    print("Total words:", len(words))
    print("Unique words:", len(frequency))
    print("Word frequency:")
    for word, count in frequency.items():
        print(f"{word}: {count}")
    if frequency:
        most_frequent = max(frequency, key=frequency.get)
        print("Most frequent word:", most_frequent)
    else:
        print("No words entered")
text = input("Enter text: ")
analyze_text(text)




# ---------------------------------------------------------
# Question 4: Product Inventory System
# ---------------------------------------------------------

# 1. Create a class called Product.

# 2. Create a constructor that accepts:
#    - name
#    - price
#    - quantity

# 3. Create a method add_stock(amount).
#    - Increase the product quantity by amount.
#    - Raise ValueError if amount is zero or negative.

# 4. Create a method sell_stock(amount).
#    - Decrease the product quantity by amount.
#    - Raise ValueError if amount is zero or negative.
#    - Raise ValueError if there is insufficient stock.

# 5. Create a method total_value().
#    - Return the total value of the available stock.
#    - Formula: price * quantity

# 6. Create a __str__() method that returns:
#    Product: Laptop, Price: 50000, Quantity: 10

# 7. Create three Product objects:
#    Laptop, 50000, 10
#    Mouse, 500, 20
#    Keyboard, 1500, 15

# 8. Add 5 laptops to the stock.

# 9. Sell 3 laptops.

# 10. Attempt to sell 20 laptops.
#     Handle the exception using try-except.

# 11. Display all three products.

# 12. Display the total inventory value of all products.

# Expected output:

# Error: Insufficient stock
# Product: Laptop, Price: 50000, Quantity: 12
# Product: Mouse, Price: 500, Quantity: 20
# Product: Keyboard, Price: 1500, Quantity: 15
# Total inventory value: 632500

# ---------------------------------------------------------
# Write your code below
# ---------------------------------------------------------


# ---------------------------------------------------------
# Question 4: Product Inventory System
# ---------------------------------------------------------

class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity
    def add_stock(self, amount):
        if amount <= 0:
            raise ValueError("Invalid stock amount")
        else:
            self.quantity += amount
    def sell_stock(self, amount):
        if amount <= 0:
            raise ValueError("Invalid stock amount")
        elif amount > self.quantity:
            raise ValueError("Insufficient stock")
        else:
            self.quantity -= amount
    def total_value(self):
        return self.price * self.quantity
    def __str__(self):
        return f"Product: {self.name}, Price: {self.price}, Quantity: {self.quantity}"
product1 = Product("Laptop", 50000, 10)
product2 = Product("Mouse", 500, 20)
product3 = Product("Keyboard", 1500, 15)
product1.add_stock(5)
product1.sell_stock(3)
try:
    product1.sell_stock(20)
except ValueError as e:
    print("Error:", e)
products = [product1, product2, product3]
total_inventory = 0
for product in products:
    print(product)
    total_inventory += product.total_value()
print("Total inventory value:", total_inventory)



# ---------------------------------------------------------
# Question 5: Student Record Manager
# ---------------------------------------------------------

# Create a student record management system using JSON.

# File name: student_records.json

# 1. Import the json module.

# 2. Create a function load_students().
#    - Open student_records.json in read mode.
#    - Load the JSON data using json.load().
#    - Return the list of students.
#    - If the file does not exist, return an empty list.

# 3. Create a function save_students(students).
#    - Open student_records.json in write mode.
#    - Save the student list using json.dump().
#    - Use indent=4.

# 4. Create a function add_student().
#    - Load existing student records.
#    - Ask the user to enter name, age and marks.
#    - Convert age to int and marks to float.
#    - Validate that age is positive.
#    - Validate that marks are between 0 and 100.
#    - Store the details in a dictionary.
#    - Append the dictionary to the student list.
#    - Save the updated list.
#    - Handle ValueError for invalid input.

# 5. Create a function view_students().
#    - Load existing student records.
#    - Display each student's name, age and marks.
#    - If no records exist, display "No students found".

# 6. Create a function calculate_average().
#    - Load existing student records.
#    - Calculate and display average marks.
#    - Handle an empty student list.

# 7. Create a menu using a while loop:

#    1. Add student
#    2. View students
#    3. Calculate average marks
#    4. Exit

# 8. Call the appropriate function based on user choice.

# 9. Handle invalid menu choices.

# ---------------------------------------------------------
# Sample student records:
# ---------------------------------------------------------

# Name: Anu
# Age: 21
# Marks: 85

# Name: Rahul
# Age: 22
# Marks: 90

# Name: Meera
# Age: 20
# Marks: 78

# Expected average marks: 84.33

# ---------------------------------------------------------
# Write your code below
# ---------------------------------------------------------

import json
def load_students():
    try:
        with open("student_records.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
def save_students(students):
     with open("student_records.json", "w") as file:
        json.dump(students, file, indent=4)
def add_student():
    students = load_students()
    try:
        name = input("Enter name: ")
        age = int(input("Enter age: "))
        marks = float(input("Enter marks: "))
        if age <= 0:
            raise ValueError("Age must be positive")
        if marks < 0 or marks > 100:
            raise ValueError("Marks must be between 0 and 100")
        student = {
            "name": name,
            "age": age,
            "marks": marks
        }
        students.append(student)
        save_students(students)
        print("Student added successfully")
    except ValueError as e:
        print("Error:", e)
def view_students():
    students = load_students()
    if not students:
        print("No students found")
    else:
        for student in students:
            print("Name:", student["name"])
            print("Age:", student["age"])
            print("Marks:", student["marks"])
            print("-" * 30)    
def calculate_average():
    students = load_students()
    if not students:
        print("No students found")
    else:
        total = 0
        for student in students:
            total += student["marks"]
        average = total / len(students)
        print(f"Average marks: {average:.2f}")
while True:
    print("\n----- Student Record Manager -----")
    print("1. Add student")
    print("2. View students")
    print("3. Calculate average marks")
    print("4. Exit")
    choice = input("Enter choice: ")
    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        calculate_average()
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice")




