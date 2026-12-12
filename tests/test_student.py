"""Unit tests for the Student model and input validation."""

import unittest

from models.student import Student
from utils.exceptions import InvalidInputError


class TestStudent(unittest.TestCase):
    """Tests for Student creation, marks, calculations, and serialization."""

    def test_create_student_cleans_inputs(self):
        student = Student(" S001 ", "  Alice   Smith ", "20")
        self.assertEqual(student.student_id, "S001")
        self.assertEqual(student.name, "Alice Smith")
        self.assertEqual(student.age, 20)
        self.assertEqual(student.marks, {})

    def test_marks_total_average_and_grades(self):
        student = Student("S001", "Alice", 20, {"Math": 95, "Science": 85})
        self.assertEqual(student.calculate_total(), 180.0)
        self.assertEqual(student.calculate_average(), 90.0)
        self.assertEqual(student.calculate_grade(), "A")

        student.add_or_update_mark("Math", 75)
        self.assertEqual(student.calculate_average(), 80.0)
        self.assertEqual(student.calculate_grade(), "B")

        student.add_or_update_mark("Science", 65)
        self.assertEqual(student.calculate_grade(), "C")

        student.add_or_update_mark("Math", 55)
        self.assertEqual(student.calculate_grade(), "D")

        student.add_or_update_mark("Science", 45)
        self.assertEqual(student.calculate_grade(), "F")

    def test_empty_marks_defaults(self):
        student = Student("S002", "Bob", 21)
        self.assertEqual(student.calculate_total(), 0)
        self.assertEqual(student.calculate_average(), 0.0)
        self.assertEqual(student.calculate_grade(), "N/A")

    def test_remove_mark(self):
        student = Student("S001", "Alice", 20, {"Math": 90})
        student.remove_mark(" Math ")
        self.assertEqual(student.marks, {})

        with self.assertRaises(InvalidInputError):
            student.remove_mark("Math")

    def test_serialization_round_trip(self):
        original = Student("S001", "Alice", 20, {"Math": 92.5})
        data = original.to_dict()
        rebuilt = Student.from_dict(data)

        self.assertEqual(rebuilt.student_id, original.student_id)
        self.assertEqual(rebuilt.name, original.name)
        self.assertEqual(rebuilt.age, original.age)
        self.assertEqual(rebuilt.marks, original.marks)

    def test_from_dict_rejects_invalid_data(self):
        with self.assertRaises(InvalidInputError):
            Student.from_dict(["not", "a", "dict"])

        with self.assertRaises(InvalidInputError):
            Student.from_dict({"student_id": "S001", "name": "Alice"})

    def test_invalid_student_fields_raise_error(self):
        invalid_calls = [
            lambda: Student("", "Alice", 20),
            lambda: Student("S 01", "Alice", 20),
            lambda: Student("S001", "Alice123", 20),
            lambda: Student("S001", "Alice", 4),
            lambda: Student("S001", "Alice", True),
            lambda: Student("S001", "Alice", 20.5),
            lambda: Student("S001", "Alice", 20, {"Math": 101}),
            lambda: Student("S001", "Alice", 20, {"Math": -1}),
            lambda: Student("S001", "Alice", 20, {"Math": True}),
            lambda: Student("S001", "Alice", 20, ["invalid"]),
        ]
        for call in invalid_calls:
            with self.subTest(call=call):
                with self.assertRaises(InvalidInputError):
                    call()


if __name__ == "__main__":
    unittest.main()
