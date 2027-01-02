
Student Management System

A menu-based console program, written in Python, for managing student records. You can add, view, update and delete students, and the records are saved so they are still there the next time you run it.

Features

• Add a student with an ID, name, age and department
• View all saved students
• Update a student's name, age or department (press Enter to keep the current value)
• Delete a student by ID
• Input checking: duplicate IDs and empty fields are rejected, and age must be a number from 1 to 120
• Saved data: records are stored in students.json

Requirements

• Python 3.6 or newer
• No extra libraries

How to run

git clone https://github.com/YOUR_USERNAME/student-management-system.git
cd student-management-system
python main.py

On some computers the command is python3 instead of python.

Example

=== Student Management System ===
1. Add student
2. View students
3. Update student
4. Delete student
5. Exit
Choose (1-5): 1
Student ID: S1
Name: Abebe
Age: 20
Department: Software
Student added.

Choosing 2 then shows:

ID: S1 | Name: Abebe | Age: 20 | Department: Software

Project structure

File 	What it does
main.py 	Shows the menu, reads and checks user input
manager.py 	StudentManager class: add, view, update and delete
student.py 	Student class: the data for one student
storage.py 	Reads and writes students.json
.gitignore 	Keeps data and cache files out of Git

students.json is created automatically after you add your first student.

How it works

1. When the program starts, StudentManager loads the saved records and turns each one into a Student object.
2. The objects are kept in a dictionary, with the student ID as the key, so a student can be found quickly.
3. The menu in main.py calls the matching function for your choice.
4. After every add, update or delete, the records are saved to the JSON file.

Python concepts used

Concept 	Where
Functions 	Menu actions and input checks in main.py
Classes and objects 	Student and StudentManager
Variables and conditions 	Input checking and menu choices
Loops 	The main menu and loading records
Lists 	The records saved to the file
Dictionaries 	Students by ID, and menu actions