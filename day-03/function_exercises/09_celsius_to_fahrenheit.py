# Convert temperature from Celsius to Fahrenheit using the formula F = C * 9/5 + 32.

def celtofah(c):
    f=(c*9/5)+32
    return f
c=int(input("enter the celcius temperature:"))
print("the fahrenheit temperature is:", celtofah(c))