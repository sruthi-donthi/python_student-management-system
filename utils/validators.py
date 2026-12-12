"""Input validation helpers for student details and marks."""

from utils.exceptions import InvalidInputError


def validate_student_id(student_id):
    """Validate and return a cleaned, non-empty student ID string."""
    if not isinstance(student_id, str) or not student_id.strip():
        raise InvalidInputError("Student ID must be a non-empty string.")
    cleaned = student_id.strip()
    if " " in cleaned:
        raise InvalidInputError("Student ID cannot contain spaces.")
    return cleaned


def validate_name(name):
    """Validate and return a cleaned student name containing letters."""
    if not isinstance(name, str) or not name.strip():
        raise InvalidInputError("Name must be a non-empty string.")
    cleaned = " ".join(name.split())
    if not cleaned.replace(" ", "").isalpha():
        raise InvalidInputError("Name must contain only letters and spaces.")
    return cleaned


def validate_age(age):
    """Validate and return age as an integer between 5 and 100."""
    if isinstance(age, (bool, float)):
        raise InvalidInputError("Age must be a whole number.")
    try:
        parsed_age = int(age)
    except (TypeError, ValueError) as exc:
        raise InvalidInputError("Age must be a whole number.") from exc

    if not (5 <= parsed_age <= 100):
        raise InvalidInputError("Age must be between 5 and 100.")
    return parsed_age


def validate_subject(subject):
    """Validate and return a cleaned, non-empty subject name."""
    if not isinstance(subject, str) or not subject.strip():
        raise InvalidInputError("Subject name must be a non-empty string.")
    return " ".join(subject.split())


def validate_mark(score):
    """Validate and return a numeric mark between 0 and 100."""
    if isinstance(score, bool):
        raise InvalidInputError("Mark must be a number between 0 and 100.")
    try:
        parsed_score = float(score)
    except (TypeError, ValueError) as exc:
        raise InvalidInputError("Mark must be a number between 0 and 100.") from exc

    if not (0 <= parsed_score <= 100):
        raise InvalidInputError("Mark must be between 0 and 100.")
    return parsed_score
