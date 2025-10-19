from student import Student
from utils import get_student_by_email, get_unique_grades

# Part 2: Create student objects
student1 = Student("Nerak", "nerak@domain.com", [88, 92])
student2 = Student("Alex", "alex@domain.com", [75, 85])
student3 = Student("Jordan", "jordan@domain.com", [90, 95])

students = [student1, student2, student3]

# Add 2 new grades to each student
for s in students:
    s.add_grade(100)
    s.add_grade(80)

# Display info for each student
print("Student Information:")
for s in students:
    s.display_info()

# Part 3: Dictionary & Set Integration
student_dict = {s.email: s for s in students}

# Test email lookup
print("\n🔍 Email Lookup Test:")
email_to_find = "nerak@domain.com"
student = get_student_by_email(email_to_find, student_dict)
if student:
    student.display_info()
else:
    print(f"No student found with email: {email_to_find}")

# Unique grades across all students
print(f"\n Unique Grades: {get_unique_grades(students)}")

# Part 4: Tuple Practice
print("\n Tuple Immutability Test:")
try:
    t = students[0].grades_tuple()
    t[0] = 99  # Attempt to modify tuple
except TypeError:
    print("Tuples are immutable. Cannot modify values.")

# Part 5: List Operations
print("\n🧹 List Operations:")
for s in students:
    removed = s.grades.pop()
    print(f"{s.name} - Removed Last Grade: {removed}")
    print(f"First Grade: {s.grades[0]}, Last Grade: {s.grades[-1]}, Total Grades: {len(s.grades)}")
