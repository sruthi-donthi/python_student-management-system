"""Unit tests for StudentManager and JSONStorage."""

from pathlib import Path
import tempfile
import unittest

from services.storage import JSONStorage
from services.student_manager import StudentManager
from utils.exceptions import (
    DuplicateStudentError,
    InvalidInputError,
    StorageError,
    StudentNotFoundError,
)


class TestStudentManager(unittest.TestCase):
    """Tests for CRUD operations, marks management, and analytics."""

    def setUp(self):
        self.manager = StudentManager()
        self.manager.add_student("S001", "Alice", 20, {"Math": 95, "Science": 91})
        self.manager.add_student("S002", "Bob", 21, {"Math": 72, "Science": 78})
        self.manager.add_student("S003", "Charlie", 19, {"Math": 50, "Science": 54})
        self.manager.add_student("S004", "Diana", 20)

    def test_add_duplicate_student_raises_error(self):
        with self.assertRaises(DuplicateStudentError):
            self.manager.add_student("S001", "Another Alice", 22)

    def test_get_all_and_search_by_id(self):
        self.assertEqual(len(self.manager.get_all_students()), 4)
        student = self.manager.get_student_by_id(" S002 ")
        self.assertEqual(student.name, "Bob")

        with self.assertRaises(StudentNotFoundError):
            self.manager.get_student_by_id("S999")

    def test_update_student_details(self):
        updated = self.manager.update_student("S001", name="Alice Johnson", age=21)
        self.assertEqual(updated.name, "Alice Johnson")
        self.assertEqual(updated.age, 21)

        with self.assertRaises(InvalidInputError):
            self.manager.update_student("S001", name="Valid Name", age=200)
        self.assertEqual(self.manager.get_student_by_id("S001").name, "Alice Johnson")

    def test_delete_student(self):
        deleted = self.manager.delete_student("S004")
        self.assertEqual(deleted.student_id, "S004")
        self.assertEqual(len(self.manager.get_all_students()), 3)

        with self.assertRaises(StudentNotFoundError):
            self.manager.delete_student("S004")

    def test_manage_marks_through_manager(self):
        self.manager.add_or_update_mark("S004", "English", 85)
        self.assertEqual(self.manager.get_student_by_id("S004").marks["English"], 85.0)

        self.manager.remove_mark("S004", "English")
        self.assertEqual(self.manager.get_student_by_id("S004").marks, {})

    def test_analyze_performance(self):
        report = self.manager.analyze_performance(pass_mark=60)
        self.assertEqual(report["total_students"], 4)
        self.assertEqual(report["graded_students"], 3)
        self.assertAlmostEqual(report["class_average"], (93.0 + 75.0 + 52.0) / 3)
        self.assertEqual(report["highest_student"].student_id, "S001")
        self.assertEqual(report["lowest_student"].student_id, "S003")
        self.assertEqual(report["passed_count"], 2)
        self.assertEqual(report["failed_count"], 1)
        self.assertEqual(report["grade_distribution"], {"A": 1, "C": 1, "F": 1, "N/A": 1})
        self.assertAlmostEqual(report["subject_averages"]["Math"], (95 + 72 + 50) / 3)
        self.assertAlmostEqual(report["subject_averages"]["Science"], (91 + 78 + 54) / 3)

    def test_top_students_and_empty_analytics(self):
        top_two = self.manager.get_top_students(limit=2)
        self.assertEqual([s.student_id for s in top_two], ["S001", "S002"])

        with self.assertRaises(InvalidInputError):
            self.manager.get_top_students(limit=0)

        empty_report = StudentManager().analyze_performance()
        self.assertEqual(empty_report["total_students"], 0)
        self.assertEqual(empty_report["graded_students"], 0)
        self.assertEqual(empty_report["class_average"], 0.0)
        self.assertIsNone(empty_report["highest_student"])
        self.assertIsNone(empty_report["lowest_student"])


class TestJSONStorage(unittest.TestCase):
    """Tests for saving and loading students from a JSON file."""

    def test_load_missing_file_returns_empty_list(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            storage = JSONStorage(Path(tmpdir) / "missing.json")
            self.assertEqual(storage.load_students(), [])

    def test_save_and_load_round_trip(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            storage = JSONStorage(Path(tmpdir) / "nested" / "students.json")
            manager = StudentManager()
            manager.add_student("S001", "Alice", 20, {"Math": 90})
            manager.add_student("S002", "Bob", 21)

            storage.save_students(manager.get_all_students())
            loaded_students = storage.load_students()

            reloaded = StudentManager(loaded_students)
            self.assertEqual(len(reloaded.get_all_students()), 2)
            self.assertEqual(reloaded.get_student_by_id("S001").marks, {"Math": 90.0})

    def test_load_corrupted_or_invalid_json_raises_storage_error(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            bad_file = Path(tmpdir) / "bad.json"
            storage = JSONStorage(bad_file)

            bad_file.write_text("{not valid json", encoding="utf-8")
            with self.assertRaises(StorageError):
                storage.load_students()

            bad_file.write_text('{"not": "a list"}', encoding="utf-8")
            with self.assertRaises(StorageError):
                storage.load_students()


if __name__ == "__main__":
    unittest.main()
