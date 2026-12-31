class Student:
    """One student record."""

    def __init__(self, student_id, name, age, department):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.department = department

    def to_dict(self):
        """Turn the object into a dictionary so it can be saved."""
        return {
            "student_id": self.student_id,
            "name": self.name,
            "age": self.age,
            "department": self.department,
        }

    def __str__(self):
        return (f"ID: {self.student_id} | Name: {self.name} | "
                f"Age: {self.age} | Department: {self.department}")
