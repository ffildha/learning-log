# Calculate and return the factorial of a given number (n!), where 0! = 1.

def factorial(n):
    if n==0:
        return 1
    else:
        fact=1
        for i in range(1,n+1):
          fact*=i
        return fact

n=int(input("enter the number to find the factorial:"))
print("the factorial of",n,"is:",factorial(n))