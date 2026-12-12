"""Persistence layer for saving and loading student records in JSON format."""

import json
from pathlib import Path

from models.student import Student
from utils.exceptions import InvalidInputError, StorageError


class JSONStorage:
    """Handles reading and writing Student records to a JSON file."""

    def __init__(self, file_path="data/students.json"):
        """Initialize storage with a target JSON file path."""
        self.file_path = Path(file_path)

    def save_students(self, students):
        """Serialize a list of Student objects and write them to the JSON file."""
        records = [student.to_dict() for student in students]
        try:
            self.file_path.parent.mkdir(parents=True, exist_ok=True)
            with self.file_path.open("w", encoding="utf-8") as file:
                json.dump(records, file, indent=4)
        except (OSError, TypeError) as exc:
            raise StorageError(f"Failed to save students to '{self.file_path}': {exc}") from exc

    def load_students(self):
        """Load Student objects from the JSON file, returning [] if not found."""
        if not self.file_path.exists():
            return []

        try:
            with self.file_path.open("r", encoding="utf-8") as file:
                content = file.read().strip()
            if not content:
                return []
            raw_data = json.loads(content)
        except (OSError, json.JSONDecodeError) as exc:
            raise StorageError(f"Failed to load students from '{self.file_path}': {exc}") from exc

        if not isinstance(raw_data, list):
            raise StorageError(
                f"Invalid JSON structure in '{self.file_path}': expected a list."
            )

        try:
            return [Student.from_dict(item) for item in raw_data]
        except (InvalidInputError, TypeError) as exc:
            raise StorageError(
                f"Corrupted student record in '{self.file_path}': {exc}"
            ) from exc
