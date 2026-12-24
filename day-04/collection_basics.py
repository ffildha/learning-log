#-------------------------------------------------------------------------
# Practice 1: Student Marks - Lists
#
# Write a Python program to:
# 1. Create a list containing 78, 85, 62, 91, 74.
# 2. Print the entire list.
# 3. Print the first and last marks.
# 4. Add a new mark of 88.
# 5. Change the third mark to 70.
# 6. Remove the mark 74.
# 7. Print the highest and lowest marks.
# 8. Calculate and print the average mark.
# 9. Sort the list in ascending order.
# 10. Print the final sorted list.
#
# Expected output:
# Highest mark: 91
# Lowest mark: 70
# Average: 82.4
# Sorted marks: [70, 78, 85, 88, 91]
#-------------------------------------------------------------------------


# 1. Create a list containing 78, 85, 62, 91, 74.
mark=[78, 85, 62, 91, 74]

# 2. Print the entire list.
print(mark)

# 3. Print the first and last marks.
print("First mark:", mark[0])
print("Last mark:", mark[-1])

# 4. Add a new mark of 88.
mark.append(88)

# 5. Change the third mark to 70.
mark[2]=70

# 6. Remove the mark 74.
mark.remove(74)

# 7. Print the highest and lowest marks
print("Highest mark:", max(mark))
print("Lowest mark:", min(mark))

# 8. Calculate and print the average mark.
avg=sum(mark)/len(mark)
print("Average:", avg)

# 9. Sort the list in ascending order.
mark.sort()

# 10. Print the final sorted list.
print("Sorted marks:",mark)




#-------------------------------------------------------------------------
# Practice 2: Student Profile - Dictionary
#
# Write a Python program to:
#
# 1. Create a dictionary with the following details:
#    name: "Anu"
#    age: 21
#    course: "Computer Science"
#    cgpa: 7.5
#
# 2. Print the entire dictionary.
# 3. Print the student's name and CGPA separately.
# 4. Update the CGPA to 8.0.
# 5. Add a new key "graduation_year" with value 2027.
# 6. Remove the "age" key.
# 7. Print all keys.
# 8. Print all values.
# 9. Check whether the key "email" exists.
# 10. Use a loop to print each key and its value.
#
# Expected final output:
# name: Anu
# course: Computer Science
# cgpa: 8.0
# graduation_year: 2027
#-------------------------------------------------------------------------

# 1. Create a dictionary with the following details:
#    name: "Anu"
#    age: 21
#    course: "Computer Science"
#    cgpa: 7.5

student={ "name":"anu","age":21,"course":"computer science","cgpa":7.5}


# 2. Print the entire dictionary.
print(student)

#3. Print the student's name and CGPA separately.
print("name:",student["name"])
print("cgpa:",student["cgpa"])

#4. Update the CGPA to 8.0.
student["cgpa"] = 8.0


#5. Add a new key "graduation_year" with value 2027.
student["graduation_year"]=2027

# 6. Remove the "age" key.
student.pop("age")

# 7. Print all keys.
print(student.keys())

# 8. Print all values.
print(student.values())

# 9. Check whether the key "email" exists.
if "email" in student:
    print("the key exists")
else:
    print("the key does not exists")

# 10. Use a loop to print each key and its value.
for i in student:
    print (i,":",student[i])



#-------------------------------------------------------------------------
# Practice 3: Student Skills - Sets
#
# Write a Python program to:
#
# 1. Create two sets:
#    student1 = {"Python", "SQL", "Git", "HTML"}
#    student2 = {"Python", "Java", "Git", "CSS"}
#
# 2. Print both sets.
# 3. Add "Machine Learning" to student1.
# 4. Remove "HTML" from student1.
# 5. Find all skills possessed by either student (union).
# 6. Find the common skills (intersection).
# 7. Find skills only student1 possesses (difference).
# 8. Find skills only student2 possesses (difference).
# 9. Find skills possessed by exactly one student
#    (symmetric difference).
# 10. Check whether "Python" exists in both sets.
#
# Expected results (order may vary):
#
# All skills:
# Python, SQL, Git, Machine Learning, Java, CSS
#
# Common skills:
# Python, Git
#
# Only student1:
# SQL, Machine Learning
#
# Only student2:
# Java, CSS
#
# Symmetric difference:
# SQL, Machine Learning, Java, CSS
#
# Python exists in both: True
#-------------------------------------------------------------------------


# 1. Create two sets:
#    student1 = {"Python", "SQL", "Git", "HTML"}
#    student2 = {"Python", "Java", "Git", "CSS"}

stud1 = {"Python", "SQL", "Git", "HTML"}
stud2 = {"Python", "Java", "Git", "CSS"}

# 2. Print both sets.
print("student 1:",stud1)
print("student 2:",stud2)

# 3. Add "Machine Learning" to student1.
stud1.add("Machine Learning")

# 4. Remove "HTML" from student1.
stud1.remove("HTML")

# 5. Find all skills possessed by either student (union).
print(stud1.union(stud2))

# 6. Find the common skills (intersection).
print(stud1.intersection(stud2))

# 7. Find skills only student1 possesses (difference).
print(stud1.difference(stud2))

# 8. Find skills only student2 possesses (difference).
print(stud2.difference(stud1))

# 9. Find skills possessed by exactly one student
print(stud1.symmetric_difference(stud2))

# 10. Check whether "Python" exists in both sets.
common = stud1.intersection(stud2)

if "Python" in common:
    print("Python exists in both sets")
else:
    print("Python does not exist in both sets")


#-------------------------------------------------------------------------
# Practice 4: Product Details - Tuples
#
# Write a Python program to:
#
# 1. Create a tuple containing:
#    ("Laptop", 45000, 5)
#    These represent product name, price and quantity.
#
# 2. Print the entire tuple.
# 3. Print the product name using indexing.
# 4. Print the quantity using negative indexing.
# 5. Unpack the tuple into three variables:
#    name, price, quantity.
# 6. Calculate the total value (price * quantity).
# 7. Print the length of the tuple.
# 8. Check whether "Laptop" exists in the tuple.
# 9. Create another tuple containing ("Electronics",).
# 10. Combine both tuples and print the result.
#
# Expected results:
# Product name: Laptop
# Quantity: 5
# Total value: 225000
# Tuple length: 3
# Laptop exists: True
# Combined tuple: ('Laptop', 45000, 5, 'Electronics')
#-------------------------------------------------------------------------

# 1. Create a tuple containing:
#    ("Laptop", 45000, 5)
#    These represent product name, price and quantity.
details=("Laptop",45000,5)

# 2. Print the entire tuple.
print(details)

# 3. Print the product name using indexing.
print("product_name:",details[0])

# 4. Print the quantity using negative indexing.
print("quantity:",details[-1])

# 5. Unpack the tuple into three variables:
#    name, price, quantity.
name,price,quantity=details
print(name)
print(price)
print(quantity)

# 6. Calculate the total value (price * quantity).
total_price=price*quantity
print("total price:",total_price)

# 7. Print the length of the tuple.
print("length:",len(details))

# 8. Check whether "Laptop" exists in the tuple.
if "Laptop" in details:
    print(" Laptop exists in the tuple ")
else:
    print("Laptop does not exists in the tuple")

# 9. Create another tuple containing ("Electronics",).
category = ("Electronics",)

# 10. Combine both tuples and print the result.
result=details+category
print("combined tuple:"result)

