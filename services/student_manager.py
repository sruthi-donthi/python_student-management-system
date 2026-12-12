"""Service layer for managing student records and marks."""

from collections import defaultdict

from models.student import Student
from utils.exceptions import DuplicateStudentError, InvalidInputError, StudentNotFoundError
from utils.validators import validate_age, validate_mark, validate_name, validate_student_id


class StudentManager:
    """Manages CRUD operations and marks for a collection of students."""

    def __init__(self, students=None):
        """Initialize the manager, optionally preloading existing Student objects."""
        self._students = {}
        if students is not None:
            for student in students:
                self._insert_student(student)

    def _insert_student(self, student):
        """Store a Student object if its ID is not already present."""
        if student.student_id in self._students:
            raise DuplicateStudentError(
                f"Student with ID '{student.student_id}' already exists."
            )
        self._students[student.student_id] = student
        return student

    def add_student(self, student_id, name, age, marks=None):
        """Create and store a new Student record."""
        student = Student(student_id, name, age, marks=marks)
        return self._insert_student(student)

    def get_all_students(self):
        """Return a list of all stored Student objects."""
        return list(self._students.values())

    def get_student_by_id(self, student_id):
        """Find and return a Student by ID, or raise StudentNotFoundError."""
        clean_id = validate_student_id(student_id)
        student = self._students.get(clean_id)
        if student is None:
            raise StudentNotFoundError(f"Student with ID '{clean_id}' not found.")
        return student

    def update_student(self, student_id, name=None, age=None):
        """Update an existing student's name and/or age."""
        student = self.get_student_by_id(student_id)
        new_name = validate_name(name) if name is not None else student.name
        new_age = validate_age(age) if age is not None else student.age
        student.name = new_name
        student.age = new_age
        return student

    def delete_student(self, student_id):
        """Delete a student record by ID and return the deleted Student."""
        student = self.get_student_by_id(student_id)
        del self._students[student.student_id]
        return student

    def add_or_update_mark(self, student_id, subject, score):
        """Add or update a subject mark for the given student."""
        student = self.get_student_by_id(student_id)
        student.add_or_update_mark(subject, score)
        return student

    def remove_mark(self, student_id, subject):
        """Remove a subject mark from the given student."""
        student = self.get_student_by_id(student_id)
        student.remove_mark(subject)
        return student

    def get_top_students(self, limit=3):
        """Return up to 'limit' graded students sorted from highest to lowest average."""
        if isinstance(limit, bool) or not isinstance(limit, int) or limit < 1:
            raise InvalidInputError("Limit must be a positive integer.")

        graded = [student for student in self._students.values() if student.marks]
        return sorted(graded, key=lambda s: s.calculate_average(), reverse=True)[:limit]

    def get_subject_averages(self):
        """Return a dictionary mapping each subject to its class-wide average mark."""
        subject_scores = defaultdict(list)
        for student in self._students.values():
            for subject, score in student.marks.items():
                subject_scores[subject].append(score)

        return {
            subject: sum(scores) / len(scores)
            for subject, scores in subject_scores.items()
        }

    def analyze_performance(self, pass_mark=60.0):
        """Return a summary dictionary analyzing overall student performance."""
        clean_pass_mark = validate_mark(pass_mark)
        all_students = self.get_all_students()
        graded = [student for student in all_students if student.marks]

        grade_distribution = {}
        for student in all_students:
            grade = student.calculate_grade()
            grade_distribution[grade] = grade_distribution.get(grade, 0) + 1

        if not graded:
            return {
                "total_students": len(all_students),
                "graded_students": 0,
                "class_average": 0.0,
                "highest_student": None,
                "lowest_student": None,
                "passed_count": 0,
                "failed_count": 0,
                "grade_distribution": grade_distribution,
                "subject_averages": {},
            }

        class_average = sum(s.calculate_average() for s in graded) / len(graded)
        highest_student = max(graded, key=lambda s: s.calculate_average())
        lowest_student = min(graded, key=lambda s: s.calculate_average())
        passed_count = sum(1 for s in graded if s.calculate_average() >= clean_pass_mark)

        return {
            "total_students": len(all_students),
            "graded_students": len(graded),
            "class_average": class_average,
            "highest_student": highest_student,
            "lowest_student": lowest_student,
            "passed_count": passed_count,
            "failed_count": len(graded) - passed_count,
            "grade_distribution": grade_distribution,
            "subject_averages": self.get_subject_averages(),
        }
