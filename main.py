from manager import StudentManager


def read_text(prompt):
    """Keep asking until the user types something."""
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("This field cannot be empty.")


def read_age(prompt, allow_empty=False):
    """Keep asking until the age is a number from 1 to 120."""
    while True:
        text = input(prompt).strip()
        if allow_empty and text == "":
            return None
        if text.isdecimal() and 1 <= int(text) <= 120:
            return int(text)
        print("Please enter a number from 1 to 120.")


def add_student(manager):
    student_id = read_text("Student ID: ")
    if manager.find_student(student_id):
        print("A student with this ID already exists.")
        return
    name = read_text("Name: ")
    age = read_age("Age: ")
    department = read_text("Department: ")
    manager.add_student(student_id, name, age, department)
    print("Student added.")


def view_students(manager):
    students = manager.get_all()
    if not students:
        print("No students yet.")
        return
    for student in students:
        print(student)


def update_student(manager):
    student_id = read_text("Student ID to update: ")
    student = manager.find_student(student_id)
    if student is None:
        print("Student not found.")
        return
    print(student)
    print("Press Enter to keep the current value.")
    name = input("New name: ").strip()
    age = read_age("New age: ", allow_empty=True)
    department = input("New department: ").strip()
    manager.update_student(student_id, name, age, department)
    print("Student updated.")


def delete_student(manager):
    student_id = read_text("Student ID to delete: ")
    if manager.delete_student(student_id):
        print("Student deleted.")
    else:
        print("Student not found.")


def main():
    manager = StudentManager()
    actions = {
        "1": add_student,
        "2": view_students,
        "3": update_student,
        "4": delete_student,
    }

    while True:
        print("\n=== Student Management System ===")
        print("1. Add student")
        print("2. View students")
        print("3. Update student")
        print("4. Delete student")
        print("5. Exit")
        choice = input("Choose (1-5): ").strip()

        if choice == "5":
            print("Goodbye!")
            break
        elif choice in actions:
            actions[choice](manager)
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
