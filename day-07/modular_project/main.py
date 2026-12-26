# ---------------------------------------------------------
# Modular Calculator - Main Program
# ---------------------------------------------------------

# 1. Import add, subtract, multiply and divide from utils.

# 2. Display a calculator menu:
#    1. Addition
#    2. Subtraction
#    3. Multiplication
#    4. Division

# 3. Ask the user to enter their choice.

# 4. Ask the user to enter two numbers using float().

# 5. Use if-elif-else to call the appropriate function.

# 6. Print the calculated result.

# 7. Handle invalid menu choices.

# 8. Use try-except to handle ValueError:
#    - Invalid numeric input
#    - Division by zero

# Test Case 1:
# Enter choice: 1
# Enter first number: 10
# Enter second number: 5
# Result: 15.0

# Test Case 2:
# Enter choice: 4
# Enter first number: 10
# Enter second number: 0
# Error: cannot divide by zero

# ---------------------------------------------------------
# Write your code below
# ---------------------------------------------------------

from utils import add, subtract, multiply, divide
from utils import add, subtract, multiply, divide
print("----- Calculator -----")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
try:
    choice = input("Enter choice: ")
    if choice in ["1", "2", "3", "4"]:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        if choice == "1":
            result = add(a, b)
        elif choice == "2":
            result = subtract(a, b)
        elif choice == "3":
            result = multiply(a, b)
        elif choice == "4":
            result = divide(a, b)
        print("Result:", result)
    else:
        print("Invalid choice")
except ValueError as e:
    print("Error:", e)