from utils.exceptions import InvalidInputError
from utils.validators import (
    validate_age,
    validate_mark,
    validate_name,
    validate_student_id,
    validate_subject,
)


class Student:
    """Represents a single student with personal details and subject marks."""

    def __init__(self, student_id, name, age, marks=None):
        """Initialize a new Student object with validated fields."""
        self.student_id = validate_student_id(student_id)
        self.name = validate_name(name)
        self.age = validate_age(age)
        self.marks = {}

        if marks is not None:
            if not isinstance(marks, dict):
                raise InvalidInputError("Marks must be provided as a dictionary.")
            for subject, score in marks.items():
                self.add_or_update_mark(subject, score)

    def add_or_update_mark(self, subject, score):
        """Add a new subject mark or update an existing subject's mark."""
        clean_subject = validate_subject(subject)
        clean_score = validate_mark(score)
        self.marks[clean_subject] = clean_score

    def remove_mark(self, subject):
        """Remove a subject mark from this student's record."""
        clean_subject = validate_subject(subject)
        if clean_subject not in self.marks:
            raise InvalidInputError(
                f"Subject '{clean_subject}' not found for student '{self.student_id}'."
            )
        del self.marks[clean_subject]

    def calculate_total(self):
        """Return the sum of all marks recorded for this student."""
        return sum(self.marks.values())

    def calculate_average(self):
        """Return the average mark, or 0.0 if no marks are recorded yet."""
        if not self.marks:
            return 0.0
        return self.calculate_total() / len(self.marks)

    def calculate_grade(self):
        """Return a letter grade based on the student's average mark."""
        if not self.marks:
            return "N/A"

        average = self.calculate_average()
        if average >= 90:
            return "A"
        if average >= 80:
            return "B"
        if average >= 70:
            return "C"
        if average >= 60:
            return "D"
        return "F"

    def to_dict(self):
        """Convert this Student object into a JSON-friendly dictionary."""
        return {
            "student_id": self.student_id,
            "name": self.name,
            "age": self.age,
            "marks": dict(self.marks),
        }

    @classmethod
    def from_dict(cls, data):
        """Create a Student object from a dictionary loaded from JSON."""
        if not isinstance(data, dict):
            raise InvalidInputError("Student record must be a dictionary.")

        for key in ("student_id", "name", "age"):
            if key not in data:
                raise InvalidInputError(f"Missing required field '{key}' in student record.")

        return cls(
            student_id=data["student_id"],
            name=data["name"],
            age=data["age"],
            marks=data.get("marks"),
        )

    def __str__(self):
        """Return a readable text summary of the student."""
        average = self.calculate_average()
        grade = self.calculate_grade()
        return (
            f"ID: {self.student_id} | Name: {self.name} | Age: {self.age} | "
            f"Marks: {self.marks} | Avg: {average:.2f} | Grade: {grade}"
        )
