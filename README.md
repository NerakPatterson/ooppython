Overview
This Python project demonstrates object-oriented programming (OOP) principles using a Student class. It integrates core Python data types — lists, tuples, sets, and dictionaries — and includes modular design across multiple files for clarity and scalability.

Objectives
Practice defining Python classes and methods
Work with lists, tuples, sets, and dictionaries
Apply OOP concepts like encapsulation and object interaction
Demonstrate modular coding practices for maintainability

Project Structure
Code
student_oop_project/
├── student.py       # Defines the Student class and its methods
├── utils.py         # Helper functions for email lookup and grade analysis
├── main.py          # Runs all logic and outputs
├── README.md        # Project documentation

Class Definition
Student class with:
name (string)
email (string)
grades (list of integers)

Methods:
add_grade(grade)
average_grade()
display_info()
grades_tuple()

Data Operations
Create 3 student objects with initial grades
Add 2 new grades to each student
Display student info and average grade
Store students in a dictionary keyed by email
Retrieve students safely using .get()
Create a set of unique grades across all students

Tuple & List Practice
Convert grades to tuple and demonstrate immutability
Use .pop() to remove last grade
Access first/last grade and count total grades

How to Run
Clone the repo
Run the script:
bash
python main.py