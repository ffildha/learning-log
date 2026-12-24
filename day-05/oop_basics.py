#-------------------------------------------------------------------------
# Exercise 1: Classes and Objects
#
# 1. Create a class called Student using pass.
#
# 2. Create two objects:
#    student1 and student2
#
# 3. Assign the following attributes:
#
#    student1:
#    name = "Anu"
#    age = 21
#    cgpa = 7.5
#
#    student2:
#    name = "Rahul"
#    age = 22
#    cgpa = 8.2
#
# 4. Print the name, age and CGPA of both students.
#
# 5. Change student1's CGPA to 8.0.
#
# 6. Print the CGPA of both students again.
#
# Expected output:
# Student 1: Anu 21 7.5
# Student 2: Rahul 22 8.2
# Updated CGPA of Anu: 8.0
# CGPA of Rahul: 8.2
#-------------------------------------------------------------------------

class student():
    pass
student1=student()
student2=student()
student1.name= "anu"
student1.age=21
student1.cgpa=7.5
student2.name= "rahul"
student2.age=22
student2.cgpa=8.2
print("student 1:", student1.name, student1.age, student1.cgpa)
print("student 2:",student2.name, student2.age, student2.cgpa)
student1.cgpa = 8.0
print("Updated CGPA of Anu:", student1.cgpa)
print("CGPA of Rahul:", student2.cgpa)



#-------------------------------------------------------------------------
# Exercise 2: Constructor and self
#
# 1. Create a class called Product.
# 2. Create an __init__ method that accepts:
#    name, price and quantity.
# 3. Store these values using self.
#
# 4. Create three Product objects:
#    product1: Laptop, 45000, 5
#    product2: Phone, 20000, 10
#    product3: Headphones, 1500, 20
#
# 5. Print the details of all three products.
# 6. Update the price of the laptop to 42000.
# 7. Print the updated laptop price.
#
# Expected output:
# Laptop 45000 5
# Phone 20000 10
# Headphones 1500 20
# Updated laptop price: 42000
#-------------------------------------------------------------------------

class product():
    def __init__(self,name,price,quantity):
        self.name=name
        self.price=price
        self.quantity=quantity
product1=product("laptop",45000,5)
product2=product("phone",20000,10)
product3=product("headphones",1500,20)

print("product 1 details:", product1.name, product1.price, product1.quantity)
print("product 2 details:", product2.name, product2.price, product2.quantity)
print("product 3 details:", product3.name, product3.price, product3.quantity)

product1.price=42000

print("updated laptop price:",product1.price)



#-------------------------------------------------------------------------
# Exercise 3: Attributes and Methods
#
# 1. Create a class called Employee.
#
# 2. Create an __init__ method that accepts:
#    name, department and salary.
#
# 3. Create a method called display_details()
#    that prints the employee's name, department
#    and salary.
#
# 4. Create a method called increase_salary(amount)
#    that adds the given amount to the salary.
#
# 5. Create two Employee objects:
#    employee1: Anu, IT, 30000
#    employee2: Rahul, Finance, 35000
#
# 6. Call display_details() for both employees.
#
# 7. Increase Anu's salary by 5000 using
#    the increase_salary() method.
#
# 8. Display both employees' details again.
#
# Expected output:
# Before salary increase:
# Anu IT 30000
# Rahul Finance 35000
#
# After salary increase:
# Anu IT 35000
# Rahul Finance 35000
#-------------------------------------------------------------------------

class employee():
    def __init__(self,name,department,salary):
        self.name=name
        self.department=department
        self.salary=salary

    def display_details(self):
        print("employee name:",self.name)
        print("employee department:",self.department)
        print("salary:",self.salary)

    def increase_salary(self,amount):
        self.salary+=amount

employee1 = employee("Anu", "IT", 30000)
employee2 = employee("Rahul", "Finance", 35000)
employee1.display_details()
employee2.display_details()
employee1.increase_salary(5000)
print("After salary increase:")
employee1.display_details()
employee2.display_details()



#-------------------------------------------------------------------------
# Exercise 4: Methods and Return Values
#
# 1. Create a class called Rectangle.
#
# 2. Create an __init__ method that accepts:
#    length and width.
#
# 3. Create a method called area() that returns
#    the area of the rectangle.
#
# 4. Create a method called perimeter() that
#    returns the perimeter of the rectangle.
#
# 5. Create two Rectangle objects:
#    rectangle1: length = 10, width = 5
#    rectangle2: length = 8, width = 4
#
# 6. Print the area and perimeter of both rectangles.
#
# 7. Calculate and print the total area of
#    both rectangles combined.
#
# Formula:
# Area = length * width
# Perimeter = 2 * (length + width)
#
# Expected output:
# Rectangle 1 area: 50
# Rectangle 1 perimeter: 30
# Rectangle 2 area: 32
# Rectangle 2 perimeter: 24
# Total area: 82
#-------------------------------------------------------------------------

class rectangle():
    def __init__(self,length,width):
        self.length=length
        self.width=width

    def area(self):
        return self.length*self.width

    def perimeter(self):
        return self.length*2+self.width*2

rectangle1=rectangle(10,5)
rectangle2=rectangle(8,4)
print("Rectangle 1 area:", rectangle1.area())
print("Rectangle 1 perimeter:", rectangle1.perimeter())
print("Rectangle 2 area:", rectangle2.area())
print("Rectangle 2 perimeter:", rectangle2.perimeter())

total_area = rectangle1.area() + rectangle2.area()
print("Total area:", total_area)

#-------------------------------------------------------------------------
# Exercise 5: Inheritance
#
# 1. Create a parent class called Vehicle.
#
# 2. Create an __init__ method that accepts:
#    brand and model.
#
# 3. Create a method called display_details()
#    that prints the brand and model.
#
# 4. Create a method called start()
#    that prints "Vehicle started".
#
# 5. Create a child class called Car that
#    inherits from Vehicle.
#
# 6. Inside Car, create a method called drive()
#    that prints "Car is driving".
#
# 7. Create another child class called Bike
#    that inherits from Vehicle.
#
# 8. Inside Bike, create a method called ride()
#    that prints "Bike is moving".
#
# 9. Create two objects:
#    car1: Toyota, Corolla
#    bike1: Honda, Activa
#
# 10. Call display_details(), start() and drive()
#     using car1.
#
# 11. Call display_details(), start() and ride()
#     using bike1.
#
# Expected output:
# Toyota Corolla
# Vehicle started
# Car is driving
#
# Honda Activa
# Vehicle started
# Bike is moving
#-------------------------------------------------------------------------
class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    def display_details(self):
        print(self.brand, self.model)
    def start(self):
        print("Vehicle started")
class Car(Vehicle):
    def drive(self):
        print("Car is driving")
class Bike(Vehicle):
    def ride(self):
        print("Bike is moving")
car1 = Car("Toyota", "Corolla")
bike1 = Bike("Honda", "Activa")
car1.display_details()
car1.start()
car1.drive()
print()
bike1.display_details()
bike1.start()
bike1.ride()

#-------------------------------------------------------------------------
# Exercise 6: The __str__ Method
#
# 1. Create a class called Book.
#
# 2. Create an __init__ method that accepts:
#    title, author and price.
#
# 3. Store these values using self.
#
# 4. Create a __str__ method that returns
#    the title, author and price as a formatted string.
#
# 5. Create two Book objects:
#
#    book1:
#    title = "Harry Potter"
#    author = "J.K. Rowling"
#    price = 500
#
#    book2:
#    title = "The Hunger Games"
#    author = "Suzanne Collins"
#    price = 450
#
# 6. Print both objects directly using print().
#
# 7. Change the price of book1 to 400.
#
# 8. Print book1 again.
#
# Expected output:
# Harry Potter | J.K. Rowling | Rs. 500
# The Hunger Games | Suzanne Collins | Rs. 450
# Harry Potter | J.K. Rowling | Rs. 400
#-------------------------------------------------------------------------
class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

    def __str__(self):
        return f"{self.title} | {self.author} | Rs. {self.price}"


book1 = Book("Harry Potter", "J.K. Rowling", 500)
book2 = Book("The Hunger Games", "Suzanne Collins", 450)

print(book1)
print(book2)

book1.price = 400

print(book1)