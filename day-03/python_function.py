# --------------------------------------------------
# Exercise: Modular ATM Simulator
#
# Initialise the account balance to Rs. 5000.
#
# Define the following four functions:
#
# 1. show_menu()
#    Display the ATM menu and return the user's choice.
#
# 2. check_balance(balance)
#    Display the current account balance.
#
# 3. deposit(balance, amount)
#    Reject zero or negative amounts.
#    Add valid amounts to the balance.
#    Return the updated balance.
#
# 4. withdraw(balance, amount)
#    Reject zero or negative amounts.
#    Prevent withdrawals exceeding the balance.
#    Return the updated balance.
#
# Use a while loop to repeatedly display the menu:
# 1. Check Balance
# 2. Deposit
# 3. Withdraw
# 4. Exit
#
# Handle invalid menu choices.
# Return the unchanged balance for rejected transactions.
# Continue until the user selects Exit.
# Do not use the global keyword.
# --------------------------------------------------


def show_menu():
    print("\n----- ATM MENU -----")
    print("1. Check balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    return input("Enter your choice: ")


def check_balance(balance):
    print(f"Your current balance is: Rs. {balance:.2f}")


def deposit(balance, amount):
    if amount <= 0:
        print("Please enter a valid amount")
    else:
        balance += amount
        print(f"Rs. {amount:.2f} deposited successfully")

    return balance


def withdraw(balance, amount):
    if amount <= 0:
        print("Please enter a valid amount")
    elif amount > balance:
        print("Insufficient funds")
    else:
        balance -= amount
        print(f"Rs. {amount:.2f} withdrawn successfully")
    return balance


balance = 5000

print("Welcome to the ATM simulator")

while True:
    opt = show_menu()

    if opt == "1":
        check_balance(balance)

    elif opt == "2":
        amount = float(input("Enter the amount to deposit: "))
        balance = deposit(balance, amount)

    elif opt == "3":
        amount = float(input("Enter the amount to withdraw: "))
        balance = withdraw(balance, amount)

    elif opt == "4":
        print("Thank you for using the ATM simulator")
        break

    else:
        print("Invalid option")