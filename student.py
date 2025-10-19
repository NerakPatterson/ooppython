class Student:
    def __init__(self, name, email, grades=None):
        self.name = name
        self.email = email
        self.grades = grades if grades else []

    def add_grade(self, grade):
        """Adds a grade to the student's grade list."""
        self.grades.append(grade)

    def average_grade(self):
        """Returns the average of all grades."""
        return sum(self.grades) / len(self.grades) if self.grades else 0

    def display_info(self):
        """Prints the student's name, email, grades, and average."""
        print(f"\nName: {self.name}")
        print(f"Email: {self.email}")
        print(f"Grades: {self.grades}")
        print(f"Average Grade: {self.average_grade():.2f}")

    def grades_tuple(self):
        """Returns the grades as a tuple."""
        return tuple(self.grades)
