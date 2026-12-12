# Student Management System (Core Python)

A command-line Student Management System built with core Python to practice software design from beginner to advanced concepts—without external frameworks.

## Features

- **Student CRUD**: Add, view all, search by ID, update details, and delete student records.
- **Marks Management**: Add, update, and remove subject-wise marks per student.
- **Calculations**: Automatically computes total marks, average score, and letter grades (`A`–`F`, or `N/A` if ungraded).
- **Performance Analytics**: Class average, highest/lowest scorers, top performers, pass/fail counts, grade distribution, and subject-wise averages.
- **JSON Persistence**: Automatically saves and loads records from `data/students.json`.
- **Validation & Error Handling**: Clean custom exceptions and input validators prevent invalid data from corrupting records.
- **Unit Tests**: Automated test suite using Python's built-in `unittest` module.

## Project Structure

```text
.
├── main.py                    # Interactive CLI menu and user flow
├── models/
│   ├── __init__.py
│   └── student.py             # Student class, grade calculations, JSON serialization
├── services/
│   ├── __init__.py
│   ├── student_manager.py     # CRUD operations, marks management, analytics
│   └── storage.py             # JSONStorage for reading/writing data/students.json
├── utils/
│   ├── __init__.py
│   ├── exceptions.py          # Custom exception hierarchy
│   └── validators.py          # Input validation functions
├── data/
│   └── .gitkeep               # Runtime JSON data is stored in data/students.json
└── tests/
    ├── __init__.py
    ├── test_student.py        # Unit tests for Student model and validation
    └── test_manager.py        # Unit tests for StudentManager and JSONStorage
```

## Requirements

- Python 3.8+ (uses only the Python Standard Library; no third-party packages required)

## How to Run

1. Open a terminal in the project root directory.
2. Start the interactive application:
   ```bash
   python3 main.py
   ```

## Running Unit Tests

Run all unit tests with:
```bash
python3 -m unittest discover -s tests -v
```
