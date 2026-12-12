"""Interactive command-line interface for the Student Management System."""

from services.storage import JSONStorage
from services.student_manager import StudentManager
from utils.exceptions import StorageError, StudentManagementError


def save_changes(manager, storage):
    """Persist all current student records to JSON storage."""
    storage.save_students(manager.get_all_students())


def display_menu():
    """Print the main menu options."""
    print("\n=== Student Management System ===")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student by ID")
    print("4. Update Student Details")
    print("5. Delete Student")
    print("6. Add or Update Mark")
    print("7. Remove Mark")
    print("8. Analyze Student Performance")
    print("9. Exit")


def print_student_details(student):
    """Print full details, marks, total, average, and grade for one student."""
    print(student)
    print(f"   Total Marks: {student.calculate_total():.2f}")


def handle_add_student(manager, storage):
    """Prompt for student details and create a new student record."""
    student_id = input("Enter Student ID: ")
    name = input("Enter Name: ")
    age = input("Enter Age: ")
    student = manager.add_student(student_id, name, age)
    save_changes(manager, storage)
    print(f"Added student: {student.name} (ID: {student.student_id})")


def handle_view_all(manager, _storage):
    """Display all stored students."""
    students = manager.get_all_students()
    if not students:
        print("No student records found.")
        return

    print(f"\n--- All Students ({len(students)}) ---")
    for student in students:
        print_student_details(student)


def handle_search_student(manager, _storage):
    """Search for a single student by ID and print their details."""
    student_id = input("Enter Student ID to search: ")
    student = manager.get_student_by_id(student_id)
    print("\n--- Student Found ---")
    print_student_details(student)


def handle_update_student(manager, storage):
    """Update an existing student's name and/or age."""
    student_id = input("Enter Student ID to update: ")
    existing = manager.get_student_by_id(student_id)
    print(f"Current details -> Name: {existing.name}, Age: {existing.age}")

    new_name = input("Enter new Name (leave blank to keep current): ")
    new_age = input("Enter new Age (leave blank to keep current): ")

    updated = manager.update_student(
        student_id,
        name=new_name if new_name.strip() else None,
        age=new_age if new_age.strip() else None,
    )
    save_changes(manager, storage)
    print("Updated:", updated)


def handle_delete_student(manager, storage):
    """Delete a student record after confirmation."""
    student_id = input("Enter Student ID to delete: ")
    student = manager.get_student_by_id(student_id)
    confirm = input(f"Delete {student.name} (ID: {student.student_id})? (y/n): ").strip().lower()
    if confirm != "y":
        print("Delete cancelled.")
        return

    deleted = manager.delete_student(student_id)
    save_changes(manager, storage)
    print(f"Deleted student: {deleted.name} (ID: {deleted.student_id})")


def handle_add_or_update_mark(manager, storage):
    """Add or update a subject mark for a student."""
    student_id = input("Enter Student ID: ")
    subject = input("Enter Subject Name: ")
    score = input("Enter Mark (0-100): ")
    student = manager.add_or_update_mark(student_id, subject, score)
    save_changes(manager, storage)
    print("Updated marks:")
    print_student_details(student)


def handle_remove_mark(manager, storage):
    """Remove a subject mark from a student."""
    student_id = input("Enter Student ID: ")
    subject = input("Enter Subject Name to remove: ")
    student = manager.remove_mark(student_id, subject)
    save_changes(manager, storage)
    print("Updated marks:")
    print_student_details(student)


def handle_analyze_performance(manager, _storage):
    """Display class-wide performance analytics."""
    report = manager.analyze_performance()
    print("\n--- Performance Analysis ---")
    print(f"Total Students : {report['total_students']}")
    print(f"Graded Students: {report['graded_students']}")

    if report["graded_students"] == 0:
        print("No marks recorded yet to analyze scores.")
        return

    top = report["highest_student"]
    low = report["lowest_student"]
    print(f"Class Average  : {report['class_average']:.2f}")
    print(f"Highest Scorer : {top.name} ({top.student_id}) - {top.calculate_average():.2f}")
    print(f"Lowest Scorer  : {low.name} ({low.student_id}) - {low.calculate_average():.2f}")
    print(f"Passed / Failed: {report['passed_count']} / {report['failed_count']}")
    print(f"Grade Counts   : {report['grade_distribution']}")

    print("Subject Averages:")
    for subject, avg in report["subject_averages"].items():
        print(f"  - {subject}: {avg:.2f}")

    top_students = manager.get_top_students(limit=3)
    print("Top Performers:")
    for rank, student in enumerate(top_students, start=1):
        print(f"  {rank}. {student.name} ({student.student_id}) - {student.calculate_average():.2f}")


def main():
    """Run the main application loop."""
    storage = JSONStorage("data/students.json")
    try:
        initial_students = storage.load_students()
    except StorageError as exc:
        print(f"Startup Error: {exc}")
        return

    manager = StudentManager(initial_students)
    actions = {
        "1": handle_add_student,
        "2": handle_view_all,
        "3": handle_search_student,
        "4": handle_update_student,
        "5": handle_delete_student,
        "6": handle_add_or_update_mark,
        "7": handle_remove_mark,
        "8": handle_analyze_performance,
    }

    while True:
        display_menu()
        try:
            choice = input("Choose an option (1-9): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting Student Management System. Goodbye!")
            break

        if choice == "9":
            print("Goodbye!")
            break

        action = actions.get(choice)
        if action is None:
            print("Invalid choice. Please enter a number from 1 to 9.")
            continue

        try:
            action(manager, storage)
        except StudentManagementError as exc:
            print(f"Error: {exc}")


if __name__ == "__main__":
    main()
