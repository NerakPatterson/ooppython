def get_student_by_email(email, student_dict):
    """Safely retrieves a student object by email."""
    return student_dict.get(email)

def get_unique_grades(students):
    """Returns a set of all unique grades across all students."""
    unique = set()
    for s in students:
        unique.update(s.grades)
    return unique
