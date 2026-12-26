#-------------------------------------------------------------------------
# Project: Bank Account Management System
#
# Problem Statement:
# Build a simple banking system using Object-Oriented Programming
# (OOP) in Python to manage bank accounts and basic transactions.
#
# Requirements:
# 1. Create a BankAccount class with owner and balance attributes.
# 2. Implement a deposit() method to add money to an account.
# 3. Implement a withdraw() method to withdraw money.
# 4. Prevent negative transactions and withdrawals exceeding
#    the available balance.
# 5. Use __str__() to display account details in a readable format.
# 6. Create a SavingsAccount subclass using inheritance.
# 7. Implement an add_interest() method to calculate and add interest.
# 8. Test the system using three accounts and multiple transactions.
#
# Concepts Practised:
# - Classes and objects
# - Constructors (__init__)
# - Attributes and self
# - Methods and return values
# - Conditional statements and validation
# - Inheritance
# - Special methods (__str__)
#
# Objective:
# Understand how OOP concepts can be combined to build a
# practical, reusable and structured Python application.
#-------------------------------------------------------------------------

class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Deposit successful")
        else:
            print("Invalid deposit amount")
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        elif amount > self.balance:
            raise ValueError("Insufficient balance.")
        else:
            self.balance -= amount
            print("Withdrawal successful")
    def __str__(self):
        return f"Account owner: {self.owner} | Balance: Rs. {self.balance}"
class SavingsAccount(BankAccount):
    def add_interest(self, rate):
        if rate > 0:
            interest = self.balance * rate / 100
            self.balance += interest
            print("Interest added successfully")
        else:
            print("Invalid interest rate")
account1 = BankAccount("Anu", 5000)
account2 = BankAccount("Rahul", 10000)
account3 = SavingsAccount("Fathima", 20000)
account1.deposit(2000)
account2.deposit(3000)
account1.deposit(-500)
account1.withdraw(1000)
account2.withdraw(5000)
try:
    account1.withdraw(10000)
except ValueError as e:
    print(e)
try:
    account2.withdraw(-500)
except ValueError as e:
    print(e)
account3.deposit(5000)
account3.withdraw(2000)
account3.add_interest(5)
account3.add_interest(-2)
print(account1)
print(account2)
print(account3)