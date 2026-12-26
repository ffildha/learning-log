# ==================================================
# EXERCISE 1: SAFE AGE INPUT
# ==================================================

# Write a Python program that:
#
# 1. Asks the user to enter their age.
# 2. Converts the input into an integer.
# 3. Prints the age if the input is valid.
# 4. Uses try and except to handle invalid input.
# 5. Prints a friendly error message instead of crashing.
#
# Expected Output 1:
# Enter your age: 21
# Your age is 21
#
# Expected Output 2:
# Enter your age: hello
# Invalid input. Please enter a number.
#
# Concepts:
# input(), int(), try, except, ValueError
# ==================================================

try:
    age = int(input("Enter your age: "))
    print(f"Your age is {age}")

except ValueError:
    print("Invalid input. Please enter a number.")


    # ==================================================
# EXERCISE 2: KEEP ASKING UNTIL VALID
# ==================================================

# Write a Python program that:
#
# 1. Asks the user to enter an integer.
# 2. Uses a while True loop.
# 3. Uses try and except to handle invalid input.
# 4. If the input is invalid, prints an error message
#    and asks the user to enter a number again.
# 5. If the input is valid, prints the number
#    and exits the loop using break.
#
# Expected Output:
#
# Enter a number: hello
# Invalid input. Try again.
# Enter a number: abc
# Invalid input. Try again.
# Enter a number: 25.5
# Invalid input. Try again.
# Enter a number: 25
# You entered: 25
#
# Concepts:
# while True, try, except, ValueError, break
# ==================================================

while True:
    try:
        age = int(input("Enter your age: "))
        print(f"Your age is {age}")
        break

    except ValueError:
        print("Invalid input. Please enter a number.")


# ==================================================
# EXERCISE 3: SAFE DIVISION CALCULATOR
# ==================================================

# Write a Python program that:
#
# 1. Asks the user to enter two numbers.
# 2. Converts both inputs into floats.
# 3. Divides the first number by the second number.
# 4. Prints the result.
# 5. Handles ValueError if the input is not a number.
# 6. Handles ZeroDivisionError if the second number
#    is zero.
# 7. Displays a different error message for each error.
#
# Expected Output 1:
# Enter first number: 10
# Enter second number: 2
# Result: 5.0
#
# Expected Output 2:
# Enter first number: hello
# Invalid input. Please enter numbers.
#
# Expected Output 3:
# Enter first number: 10
# Enter second number: 0
# Cannot divide by zero.
#
# Concepts:
# try, except, float(), ValueError, ZeroDivisionError
# ==================================================

try:
    num1 = float(input("enter the first number:"))
    num2 = float(input("enter the second number:"))
    result = num1/num2
    print(f"{num1}divided by {num2} is equal to {result}")
except ValueError:
    print("invalid input,try again")
except ZeroDivisionError:
    print("not divisible by zero")



    # ==================================================
# EXERCISE 4: SAFE SQUARE CALCULATOR
# ==================================================

# Write a Python program that:
#
# 1. Asks the user to enter an integer.
# 2. Converts the input inside the try block.
# 3. Handles invalid input using except ValueError.
# 4. Uses else to calculate and print the square
#    of the number if the input is valid.
# 5. Uses finally to print "Calculation completed."
#    whether the input is valid or invalid.
#
# Expected Output 1:
# Enter a number: 5
# Square: 25
# Calculation completed.
#
# Expected Output 2:
# Enter a number: hello
# Invalid input.
# Calculation completed.
#
# Concepts:
# try, except, else, finally
# ==================================================

try:
    number=int(input("enter the number:"))

except ValueError:
    print("invalid value!!,try again")

else:
    print(number**2,"is the square")

finally:
    print("calculation complete")

    # ==================================================
# EXERCISE 5: MARKS VALIDATION
# ==================================================

# Write a Python program that:
#
# 1. Creates a function called validate_marks(marks).
#
# 2. Inside the function, checks whether marks
#    are below 0 or above 100.
#
# 3. If the marks are invalid, raises a ValueError
#    with the message:
#    "Marks must be between 0 and 100."
#
# 4. If the marks are valid, prints the marks.
#
# 5. Outside the function, creates a try block.
#
# 6. Inside try, asks the user to enter their marks,
#    converts the input into an integer and calls
#    the validate_marks() function.
#
# 7. Uses except ValueError as e to catch the error
#    and print its message.
#
# Expected Output 1:
# Enter marks: 85
# Valid marks: 85
#
# Expected Output 2:
# Enter marks: 120
# Marks must be between 0 and 100.
#
# Expected Output 3:
# Enter marks: -10
# Marks must be between 0 and 100.
#
# Concepts:
# Functions, if, or, raise, ValueError,
# try, except, exception objects
# ==================================================

def validate_marks(marks):
    if marks<0 or marks>100:
        raise ValueError("marks must be between 0 and 100")
    print("Valid mark:", marks)
try:
    marks = int(input("Enter marks: "))
    validate_marks(marks)
except ValueError as e:
    print(e)

