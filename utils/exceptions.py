"""Custom exceptions for the Student Management System."""


class StudentManagementError(Exception):
    """Base exception for all Student Management System errors."""


class InvalidInputError(StudentManagementError):
    """Raised when user or student input fails validation."""


class StudentNotFoundError(StudentManagementError):
    """Raised when a requested student ID does not exist."""


class DuplicateStudentError(StudentManagementError):
    """Raised when trying to add a student with an existing ID."""


class StorageError(StudentManagementError):
    """Raised when loading from or saving to storage fails."""
