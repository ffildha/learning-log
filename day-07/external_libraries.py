# ---------------------------------------------------------
# Question 1: Mathematical Calculator
# ---------------------------------------------------------

# 1. Import the math module.

# 2. Given number = 25, calculate:
#    - Square root using math.sqrt()
#    - Factorial of 5 using math.factorial()
#    - 2 raised to the power of 3 using math.pow()

# 3. Given decimal = 7.6, calculate:
#    - Round upward using math.ceil()
#    - Round downward using math.floor()

# 4. Given radius = 5, calculate:
#    - Area of a circle using math.pi
#    - Formula: pi * radius ** 2

# 5. Display all results.
#    Display the circle area to two decimal places.

# Expected output:

# Square root: 5.0
# Factorial: 120
# Power: 8.0
# Ceiling: 8
# Floor: 7
# Circle area: 78.54

# ---------------------------------------------------------
# Write your code below
# ---------------------------------------------------------

# ---------------------------------------------------------
# Question 1: Mathematical Calculator
# ---------------------------------------------------------

import math
number = 25
decimal = 7.6
radius = 5
print("Square root:", math.sqrt(number))
print("Factorial:", math.factorial(5))
print("Power:", math.pow(2, 3))
print("Ceiling:", math.ceil(decimal))
print("Floor:", math.floor(decimal))
area = math.pi * radius ** 2
print(f"Circle area: {area:.2f}")



# ---------------------------------------------------------
# Question 2: Random Password Generator
# ---------------------------------------------------------

# 1. Import the random and string modules.

# 2. Ask the user to enter the password length.

# 3. Create a variable called characters containing:
#    - Uppercase letters
#    - Lowercase letters
#    - Digits
#    - Special characters

# 4. Use the following:
#    string.ascii_letters
#    string.digits
#    string.punctuation

# 5. Create an empty string called password.

# 6. Use a for loop to repeat for the given length.

# 7. Use random.choice(characters) to select
#    one random character during each iteration.

# 8. Add the selected character to the password.

# 9. Display the generated password.

# Example output:

# Enter password length: 10
# Generated password: aB7@k9#Lm2

# Note: The output will be different each time.

# ---------------------------------------------------------
# Write your code below
# ---------------------------------------------------------

# ---------------------------------------------------------
# Question 2: Random Password Generator
# ---------------------------------------------------------

import random
import string
length = int(input("Enter password length: "))
characters = string.ascii_letters + string.digits + string.punctuation
password = ""
for i in range(length):
    character = random.choice(characters)
    password += character
print("Generated password:", password)



# ---------------------------------------------------------
# Question 3: NumPy Numerical Data Analyzer
# ---------------------------------------------------------

# 1. Import numpy using the alias np.

# 2. Create a NumPy array containing:
#    [45, 78, 92, 34, 67, 88, 56, 73, 29, 95]

# 3. Calculate and display:
#    - Total number of elements
#    - Sum
#    - Mean
#    - Median
#    - Maximum
#    - Minimum
#    - Standard deviation

# 4. Add 5 to every element in the array.

# 5. Multiply every element by 2.

# 6. Display only the elements greater than 60
#    using boolean filtering.

# Expected output:

# Total elements: 10
# Sum: 657
# Mean: 65.7
# Median: 70.0
# Maximum: 95
# Minimum: 29
# Standard deviation: approximately 22.23

# After adding 5:
# [50 83 97 39 72 93 61 78 34 100]

# After multiplying by 2:
# [90 156 184 68 134 176 112 146 58 190]

# Elements greater than 60:
# [78 92 67 88 73 95]

# Perform each operation on the original array.

# ---------------------------------------------------------
# Write your code below
# ---------------------------------------------------------

# ---------------------------------------------------------
# Question 3: NumPy Numerical Data Analyzer
# ---------------------------------------------------------

import numpy as np
numbers = np.array([45, 78, 92, 34, 67, 88, 56, 73, 29, 95])
print("Total elements:", np.size(numbers))
print("Sum:", np.sum(numbers))
print("Mean:", np.mean(numbers))
print("Median:", np.median(numbers))
print("Maximum:", np.max(numbers))
print("Minimum:", np.min(numbers))
print(f"Standard deviation: {np.std(numbers):.2f}")
print("After adding 5:", numbers + 5)
print("After multiplying by 2:", numbers * 2)
print("Elements greater than 60:", numbers[numbers > 60])