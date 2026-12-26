# ---------------------------------------------------------
# Modular Calculator - Utility Functions
# ---------------------------------------------------------

# 1. Create a function add(a, b).
#    Return the sum of two numbers.

# 2. Create a function subtract(a, b).
#    Return the difference between two numbers.

# 3. Create a function multiply(a, b).
#    Return the product of two numbers.

# 4. Create a function divide(a, b).
#    If b is zero, raise a ValueError with the message:
#    "Cannot divide by zero"
#    Otherwise, return the division result.

# ---------------------------------------------------------
# Write your code below
# ---------------------------------------------------------

def add(a,b):
    return a+b

def subtract(a,b):
    return a-b

def multiply(a,b):
    return a*b

def divide(a,b):
    if b==0:
        raise ValueError("cannot divide by zero")
    else:
        return a/b