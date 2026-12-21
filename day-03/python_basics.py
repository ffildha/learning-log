# DAY 03 - PYTHON BASICS
# Variables, Data Types, Operators and Control Flow


# --------------------------------------------------
# Question 1: Student Profile
# Accept a student's name, age, CGPA and graduation year.
# Display a formatted student profile using f-strings.


std_name=input("enter the name of the student:")
std_age=int(input("enter the age of the student:"))
std_cgpa=float(input("enter the CGPA of the student:"))
std_grad_year=int(input("enter the graduation year of the student:"))

print("Student Profile:")
print(f"Name: {std_name}")
print(f"Age: {std_age}")
print(f"CGPA: {std_cgpa:.2f}")
print(f"Graduation Year: {std_grad_year}")



# --------------------------------------------------
# Question 2: Shopping Bill
# Accept a product name, unit price, quantity and
# discount percentage.
# Calculate the original amount, discount amount
# and final payable amount.

product=input("enter the product name:")
unit_price=float(input("enter the price of each unit of the product:"))
quantity=int(input("enter the no of units of the product:"))
discount=float(input("enter the discount percentage:"))

org_amount=unit_price*quantity
discount_amount=org_amount*(discount/100)
final_amount=org_amount-discount_amount

print("shopping bill:")
print(f"product name: {product}")
print(f"unit price:{unit_price:.2f}")
print(f"quantity:{quantity}")
print(f"discount percentage applied:{discount:.2f}%")
print(f"original amount:{org_amount:.2f}")
print(f"discount amount:{discount_amount:.2f}")
print(f"final payable amount:{final_amount:.2f}")




# --------------------------------------------------
# Question 3: Time Converter
# Accept a non-negative integer representing seconds.
# Convert it into hours, minutes and seconds.
# Display the result in a readable format.

second=int(input("enter the time in seconds:"))
if second<0:
    print("please enter a non-negative integer")
else:
    hours=second//3600
    minutes=(second%3600)//60
    seconds=second%60
    print(f"{second} seconds is equal to {hours} hours, {minutes} minutes and {seconds} seconds")



# --------------------------------------------------
# Question 4: Number Classification
# Accept an integer from the user.
# Determine whether it is positive, negative or zero.
# Also determine whether it is even or odd.


num=int(input("enter the number:"))
if num>0:
    print(f"{num} is a positive number")
elif num<0:
    print(f"{num} is a negative number")
else:
    print(f"{num} is zero")

if num%2==0:
    print(f"{num} is even number")
else:
    print(f"{num} is odd number")





# --------------------------------------------------
# Question 5: Largest of Three
# Accept three numbers from the user.
# Find the largest number without using max().
# Handle equal numbers correctly.


num1=int(input("enter the first number:"))
num2=int(input("enter the 2nd number:"))
num3=int(input("enter the 3rd number:"))
if num1>=num2 and num1>=num3:
    print(f"{num1} is the largest number")
elif num2>=num1 and num2>=num3:
    print(f"{num2} is the largest number")
else:
    print(f"{num3} is the largest number")




# --------------------------------------------------
# Question 6: Grade Calculator
# Accept marks out of 100 from the user.
# Assign grades according to the following conditions:
# 90-100 : A
# 80-89  : B
# 70-79  : C
# 60-69  : D
# 50-59  : E
# Below 50: Fail
# Reject marks outside the valid range of 0 to 100.
# For decimal marks, use the same lower grade boundaries.

marks=float(input("enter the mark out of 100"))
if marks<0 or marks>100:
    print("please enter a valid mark between 0 and 100")
elif marks>=90:
    print("grade A")
elif marks >= 80:
    print("Grade B")
elif marks >= 70:
    print("Grade C")
elif marks >= 60:
    print("Grade D")
elif marks >= 50:
    print("Grade E")
else:
    print("Fail")



# --------------------------------------------------
# Question 7: Simple Calculator
# Accept two numbers and an arithmetic operator.
# Supported operators: +, -, *, /, %, **
# Perform the selected operation and display the result.
# Handle division by zero, modulo by zero
# and invalid operators.

num1=float(input("enter the first number:"))
num2=float(input("enter the second number:"))
operator=input("enter the operator (+, -, *, /, %, **):")

if operator == "+":
    result = num1 + num2
elif operator == "-":
    result = num1 - num2
elif operator == "*":
    result = num1 * num2
elif operator == "/":
    if num2 != 0:
        result = num1 / num2
    else:
        print("Error: Division by zero is not allowed.")
        result = None
elif operator == "%":
    if num2 != 0:
        result = num1 % num2
    else:
        print("Error: Modulo by zero is not allowed.")
        result = None
elif operator == "**":
    result = num1 ** num2
else:
    print("Error: Invalid operator.")
    result = None

if result is not None:
    print(f"The result of {num1} {operator} {num2} is: {result}")

# --------------------------------------------------
# Question 8: Multiplication Table
# Accept an integer from the user.
# Display its multiplication table from 1 to 10
# using a for loop.

num=int(input("enter an integer:"))
print(f"multiplication table of {num} is:")
for i in range(1,11):
    result=num*i
    print(f"{num} x {i} = {result}")

# --------------------------------------------------
# Question 9: Number Statistics
# Accept a positive integer N from the user.
# Calculate the sum of all integers from 1 to N.
# Count the even and odd numbers in this range.
# Display the sum, even count and odd count.

num=int(input("enter a positive number:"))
if num<=0:
    print("enter a positive number")
else:
    total=0
    even=0
    odd=0
    for i in range(1,num+1):
        total+=i
        if i%2==0:
            even+=1
        else: 
            odd+=1

    print(f"sum of all integers from 1 to {num} is: {total}")
    print(f"count of even numbers from 1 to {num} is: {even}")
    print(f"count of odd numbers from 1 to {num} is: {odd}")




# --------------------------------------------------
# Question 10: ATM Simulator
# Initialise the account balance to Rs. 5000.
# Repeatedly display the following menu:
# 1. Check Balance
# 2. Deposit
# 3. Withdraw
# 4. Exit
# Update the balance after each valid transaction.
# Prevent withdrawals exceeding the available balance.
# Reject zero or negative transaction amounts.
# Handle invalid menu choices.
# Continue until the user selects Exit.

balance = 5000
print("Welcome to the ATM simulator")
while True:
    opt = input("\nSelect an option from the menu:\n1. Check balance\n2. Deposit\n3. Withdraw\n4. Exit\nEnter your choice: ")
    if opt == "1":
        print(f"Your current bank balance is: Rs. {balance:.2f}")

    elif opt == "2":
        deposit = float(input("Enter the amount to deposit: "))

        if deposit <= 0:
            print("Please enter a valid amount")
        else:
            balance += deposit
            print(f"Rs. {deposit:.2f} deposited successfully")

    elif opt == "3":
        withdraw = float(input("Enter the amount to withdraw: "))

        if withdraw <= 0:
            print("Please enter a valid amount")
        elif withdraw > balance:
            print("Insufficient funds")
        else:
            balance -= withdraw
            print(f"Rs. {withdraw:.2f} withdrawn successfully")

    elif opt == "4":
        print("Thank you for using the ATM simulator")
        break

    else:
        print("Invalid option")