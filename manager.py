from student import Student
from storage import load_records, save_records


class StudentManager:
    """Add, view, update and delete students."""

    def __init__(self):
        # Dictionary: student ID -> Student object
        self.students = {}
        for record in load_records():
            student = Student(**record)
            self.students[student.student_id] = student

    def save(self):
        records = [student.to_dict() for student in self.students.values()]
        save_records(records)

    def add_student(self, student_id, name, age, department):
        if student_id in self.students:
            return False
        self.students[student_id] = Student(student_id, name, age, department)
        self.save()
        return True

    def get_all(self):
        return list(self.students.values())

    def find_student(self, student_id):
        return self.students.get(student_id)

    def update_student(self, student_id, name=None, age=None, department=None):
        student = self.find_student(student_id)
        if student is None:
            return False
        if name:
            student.name = name
        if age is not None:
            student.age = age
        if department:
            student.department = department
        self.save()
        return True

    def delete_student(self, student_id):
        if student_id not in self.students:
            return False
        del self.students[student_id]
        self.save()
        return True
