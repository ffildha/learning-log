/*
===============================================================
                     STUDENTS TABLE
===============================================================
| id | name  | age | course | marks | city      |
|----|-------|-----|--------|-------|-----------|
| 1  | Anu   | 21  | CSE    | 85    | Kochi     |
| 2  | Rahul | 22  | ECE    | 90    | Kozhikode |
| 3  | Meera | 20  | CSE    | 78    | Kochi     |
| 4  | Arun  | 23  | ME     | 88    | Kannur    |
| 5  | Diya  | 20  | CSE    | 65    | Kozhikode |
| 6  | Neha  | 21  | ECE    | 92    | Thrissur  |
| 7  | Arjun | 22  | ME     | 55    | Kannur    |
| 8  | Sara  | 21  | CSE    | 95    | Kochi     |
| 9  | Adil  | 20  | ECE    | 72    | NULL      |
| 10 | Amina | 22  | CSE    | 80    | Kozhikode |
===============================================================
*/

-- ==================================================
-- DAY 6: SQL PRACTICE
-- Topics: SELECT, WHERE, Filtering
-- Database: Student Management
-- ==================================================


-- CREATE SAMPLE TABLE

CREATE TABLE students (
    id INTEGER PRIMARY KEY,
    name VARCHAR(50),
    age INTEGER,
    course VARCHAR(20),
    marks INTEGER,
    city VARCHAR(50)
);


-- INSERT SAMPLE DATA

INSERT INTO students VALUES
(1, 'Anu', 21, 'CSE', 85, 'Kochi'),
(2, 'Rahul', 22, 'ECE', 90, 'Kozhikode'),
(3, 'Meera', 20, 'CSE', 78, 'Kochi'),
(4, 'Arun', 23, 'ME', 88, 'Kannur'),
(5, 'Diya', 20, 'CSE', 65, 'Kozhikode'),
(6, 'Neha', 21, 'ECE', 92, 'Thrissur'),
(7, 'Arjun', 22, 'ME', 55, 'Kannur'),
(8, 'Sara', 21, 'CSE', 95, 'Kochi'),
(9, 'Adil', 20, 'ECE', 72, NULL),
(10, 'Amina', 22, 'CSE', 80, 'Kozhikode');


-- ==================================================
-- PART 1: BASIC SELECT QUERIES
-- ==================================================

-- Q1. Display all student records.

select * from students;


-- Q2. Display only student names.

select name from students;


-- Q3. Display student names and marks.

select name,marks from students;


-- Q4. Display student names, ages and courses.

select name, age, course from students;


-- ==================================================
-- PART 2: NUMERIC FILTERING
-- ==================================================

-- Q5. Find the student whose ID is 5.

select * from students
where id = 5;


-- q6. find students who scored above 80.

select * from students
where marks > 80;


-- q7. find students who scored below 70.

select * from students
where marks < 70;


-- q8. find students aged 21 or older.

select * from students
where age >= 21;


-- q9. find students who are not 20 years old.

select * from students
where age != 20;


-- q10. find students with marks between 70 and 90.

select * from students
where marks between 70 and 90;


-- q11. find students whose age is not between 20 and 21.

select * from students
where age not between 20 and 21;


-- q12. find students whose ids are 1, 3 or 5.

select * from students
where id in (1, 3, 5);


-- ==================================================
-- part 3: text filtering
-- ==================================================

-- q13. find all cse students.

select * from students
where course = 'CSE';


-- q14. find students who are not studying cse.

select * from students
where course != 'CSE';


-- q15. find students from kochi.

select * from students
where city = 'Kochi';


-- q16. find students whose names start with a.

select * from students
where name like 'A%';


-- q17. find students whose names end with a.

select * from students
where name like '%a';


-- q18. find students whose names contain 'ru'.

select * from students
where name like '%ru%';


-- q19. find students whose names contain exactly
-- four characters.

select * from students
where name like '____';


-- q20. find students studying either cse or ece.

select * from students
where course in ('CSE', 'ECE');


-- q21. find students who are not studying cse or ece.

select * from students
where course not in ('CSE', 'ECE');


-- ==================================================
-- part 4: logical operators
-- ==================================================

-- q22. find cse students who scored above 80.

select * from students
where course = 'CSE' and marks > 80;


-- q23. find students from kochi or kannur.

select * from students
where city = 'Kochi' or city = 'Kannur';


-- q24. find students who are not studying me.

select * from students
where not course = 'ME';


-- q25. find students studying cse or ece
-- who scored at least 85.

select * from students
where (course = 'CSE' or course = 'ECE')
and marks >= 85;


-- ==================================================
-- part 5: null and duplicate values
-- ==================================================

-- q26. find students whose city is missing.

select * from students
where city is null;


-- q27. find students whose city is available.

select * from students
where city is not null;


-- q28. display all unique courses.

select distinct course from students;


-- q29. display all unique cities, excluding null.

select distinct city from students
where city is not null;


-- q30. display unique combinations of course and city.

select distinct course, city from students;


-- ==================================================
-- end of day 6 sql practice
-- ==================================================