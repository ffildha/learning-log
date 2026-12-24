#-------------------------------------------------------------------------
# Exercise 1: Remove Duplicates Using a Set
#
# Write a Python program to remove duplicate elements
# from a list using a set.
#
# Input:
# numbers = [10, 20, 10, 30, 40, 20, 50, 30]
#
# Requirements:
# 1. Create the given list.
# 2. Remove duplicate elements using a set.
# 3. Convert the result back into a list.
# 4. Print the original list.
# 5. Print the list without duplicates.
# 6. Print the number of duplicates removed.
#
# Expected output:
# Original list: [10, 20, 10, 30, 40, 20, 50, 30]
# Unique elements: [10, 20, 30, 40, 50]
# Duplicates removed: 3
#
# Note: The order of unique elements may vary.
#-------------------------------------------------------------------------
numbers = [10, 20, 10, 30, 40, 20, 50, 30]
num_count=len(numbers)
uniqueset=set(numbers)
unique_length=len(uniqueset)
duplicates=num_count-unique_length
unique=list(uniqueset)
print("original list:",numbers)
print("unique elements:",unique)
print("duplicates removed:",duplicates)

#-------------------------------------------------------------------------
# Exercise 2: Word Frequency Counter
#
# Write a Python program to count how many times
# each word appears in a sentence using a dictionary.
#
# Input:
# text = "python is easy and python is powerful"
#
# Requirements:
# 1. Create the given string.
# 2. Split the sentence into individual words.
# 3. Create an empty dictionary.
# 4. Loop through each word.
# 5. If the word already exists in the dictionary,
#    increase its count by 1.
# 6. Otherwise, add the word with a count of 1.
# 7. Print the frequency dictionary.
# 8. Print each word and its frequency separately.
#
# Expected output:
# {'python': 2, 'is': 2, 'easy': 1, 'and': 1, 'powerful': 1}
#
# python: 2
# is: 2
# easy: 1
# and: 1
# powerful: 1
#-------------------------------------------------------------------------
text = "python is easy and python is powerful"
words = text.split()
frequency = {}
for i in words:
    if i in frequency:
        frequency[i] = frequency[i] + 1
    else:
        frequency[i] = 1
print(frequency)
for key, value in frequency.items():
    print(key, ":", value)


#-------------------------------------------------------------------------
# Exercise 3: Find the Second Largest Number
#
# Write a Python program to find the second largest
# distinct number in a list.
#
# Input:
# numbers = [45, 12, 89, 34, 67, 89, 23]
#
# Requirements:
# 1. Create the given list.
# 2. Remove duplicate numbers.
# 3. Sort the unique numbers.
# 4. Find the largest number.
# 5. Find the second largest number.
# 6. Print both results.
#
# Expected output:
# Largest number: 89
# Second largest number: 67
#
# Additional test cases:
# [10, 20, 30, 40] -> 30
# [5, 5, 3, 2] -> 3
# [-10, -5, -20, -2] -> -5
#
# Bonus:
# If the list contains fewer than two distinct numbers,
# print "No second largest number".
#-------------------------------------------------------------------------
numbers = [45, 12, 89, 34, 67, 89, 23]
unique=set(numbers)
unique_list=list(unique)
unique_list.sort()
length=len(unique_list)
if length == 0:
    print("no element in the list")
else:
    print("largest number:",unique_list[-1])
if length < 2:
    print("No second largest number")
else:
    print("second largest number:",unique_list[-2])


#-------------------------------------------------------------------------
# Exercise 4: Merge Two Dictionaries
#
# Write a Python program to combine two dictionaries
# into a single dictionary.
#
# Input:
# student = {"name": "Anu", "age": 21, "cgpa": 7.5}
# academic = {"course": "CSE", "cgpa": 8.0, "year": 2027}
#
# Requirements:
# 1. Create the two dictionaries.
# 2. Merge them into a new dictionary.
# 3. If a key exists in both dictionaries,
#    use the value from the second dictionary.
# 4. Print both original dictionaries.
# 5. Print the merged dictionary.
# 6. Print the total number of keys.
# 7. Print each key and value separately.
# 8. Do not modify the original dictionaries.
#
# Expected output:
# Merged dictionary:
# {'name': 'Anu', 'age': 21, 'cgpa': 8.0,
#  'course': 'CSE', 'year': 2027}
#
# Total keys: 5
#
# name: Anu
# age: 21
# cgpa: 8.0
# course: CSE
# year: 2027
#-------------------------------------------------------------------------
student = {"name": "Anu", "age": 21, "cgpa": 7.5}
academic = {"course": "CSE", "cgpa": 8.0, "year": 2027}
merged={}
merged.update(student)
merged.update(academic)
print("merged dictionary:",merged)
total=len(merged)
print("Total keys:",total)
print("Student dictionary:", student)
print("Academic dictionary:", academic)
for key,value in merged.items():
    print(key ,":",value)


#-------------------------------------------------------------------------
# Exercise 5: Find Common Elements in Two Lists
#
# Write a Python program to find the common elements
# between two lists without duplicates.
#
# Input:
# list1 = [10, 20, 30, 40, 50, 20]
# list2 = [30, 40, 60, 70, 10, 30]
#
# Requirements:
# 1. Create the two lists.
# 2. Convert both lists into sets.
# 3. Find the common elements.
# 4. Convert the result back into a list.
# 5. Sort the resulting list in ascending order.
# 6. Print both original lists.
# 7. Print the common elements.
# 8. Print the number of common elements.
#
# Expected output:
# Common elements: [10, 30, 40]
# Number of common elements: 3
#
# Bonus:
# If there are no common elements,
# print "No common elements found".
#-------------------------------------------------------------------------
list1 = [10, 20, 30, 40, 50, 20]
list2 = [30, 40, 60, 70, 10, 30]
set1 = set(list1)
set2 = set(list2)
common = set1.intersection(set2)
common_list = list(common)
common_list_sorted = sorted(common_list)
len_common = len(common_list_sorted)
print("Original list 1:", list1)
print("Original list 2:", list2)
if len_common == 0:
    print("No common elements found")
else:
    print("Common elements:", common_list_sorted)

print("Number of common elements:", len_common)

#-------------------------------------------------------------------------
# Exercise 6: Sort Tuples by Second Value
#
# Write a Python program to sort a list of tuples
# based on the second element of each tuple.
#
# Input:
# students = [("Anu", 85), ("Rahul", 72),
#             ("Meera", 95), ("Arjun", 68), ("Diya", 90)]
#
# Each tuple contains a student's name and mark.
#
# Requirements:
# 1. Create the given list of tuples.
# 2. Print the original list.
# 3. Sort the students by marks in ascending order.
# 4. Print the sorted list.
# 5. Sort the students by marks in descending order.
# 6. Print the descending sorted list.
# 7. Print the name and mark of the highest-scoring student.
# 8. Do not modify the original list.
#
# Expected output:
#
# Ascending order:
# [('Arjun', 68), ('Rahul', 72), ('Anu', 85),
#  ('Diya', 90), ('Meera', 95)]
#
# Descending order:
# [('Meera', 95), ('Diya', 90), ('Anu', 85),
#  ('Rahul', 72), ('Arjun', 68)]
#
# Highest-scoring student: Meera
# Highest mark: 95
#-------------------------------------------------------------------------

students = [("Anu", 85), ("Rahul", 72),
            ("Meera", 95), ("Arjun", 68), ("Diya", 90)]
print("Original list:", students)
def get_mark(student):
    return student[1]
ascending = sorted(students, key=get_mark)
print("Ascending order:", ascending)
descending = sorted(students, key=get_mark, reverse=True)
print("Descending order:", descending)
highest = descending[0]
print("Highest-scoring student:", highest[0])
print("Highest mark:", highest[1])


#-------------------------------------------------------------------------
# Exercise 7: Reverse a List
#
# Write a Python program to reverse a list without
# using the reverse() or reversed() methods.
#
# Input:
# numbers = [10, 20, 30, 40, 50, 60]
#
# Requirements:
# 1. Create the given list.
# 2. Print the original list.
# 3. Create an empty list.
# 4. Use a loop to reverse the elements.
# 5. Store the reversed elements in the new list.
# 6. Print the reversed list.
# 7. Do not modify the original list.
#
# Expected output:
# Original list: [10, 20, 30, 40, 50, 60]
# Reversed list: [60, 50, 40, 30, 20, 10]
#
# Bonus:
# Reverse the list using slicing instead of a loop.
#-------------------------------------------------------------------------
numbers = [10, 20, 30, 40, 50, 60]
print("Original list:", numbers)
reverse = []
for i in range(len(numbers)-1, -1, -1):
    reverse.append(numbers[i])
print("Reversed list:", reverse)





#-------------------------------------------------------------------------
# Exercise 8: Group Names by First Letter
#
# Write a Python program to group names based on
# their first letter using a dictionary.
#
# Input:
# names = ["Anu", "Arjun", "Meera", "Rahul",
#          "Diya", "Manu", "Riya", "Akhil"]
#
# Requirements:
# 1. Create the given list of names.
# 2. Create an empty dictionary called groups.
# 3. Loop through each name in the list.
# 4. Extract the first letter of each name.
# 5. If the letter is not in the dictionary,
#    create a new key with an empty list as its value.
# 6. Append the name to the corresponding list.
# 7. Print the dictionary.
# 8. Print each letter and its corresponding names
#    using a loop.
#
# Expected output:
#
# A : ['Anu', 'Arjun', 'Akhil']
# M : ['Meera', 'Manu']
# R : ['Rahul', 'Riya']
# D : ['Diya']
#
# Bonus:
# Print the number of names in each group.
#-------------------------------------------------------------------------

names = ["Anu", "Arjun", "Meera", "Rahul",
         "Diya", "Manu", "Riya", "Akhil"]
groups = {}
for name in names:
    letter = name[0]
    if letter not in groups:
        groups[letter] = []
    groups[letter].append(name)
print("Grouped names:", groups)
for key, value in groups.items():
    print(key, ":", value)
for key, value in groups.items():
    print(key, ":", len(value), "names")