import json
import os

FILE = "students.json"


class StudentManager:

    def __init__(self):
        self.students = []
        self.load_students()

    def load_students(self):
        if os.path.exists(FILE):
            with open(FILE, "r") as file:
                self.students = json.load(file)
        else:
            self.students = []

    def save_students(self):
        with open(FILE, "w") as file:
            json.dump(self.students, file, indent=4)

    def add_student(self):
        try:
            student_id = input("Enter Student ID: ")
            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            course = input("Enter Course: ")

            student = {
                "id": student_id,
                "name": name,
                "age": age,
                "course": course
            }

            self.students.append(student)
            self.save_students()

            print("✅ Student Added Successfully")

        except ValueError:
            print("❌ Invalid input")

    def view_students(self):
        if not self.students:
            print("No students found")
            return

        for student in self.students:
            print(
                f"ID: {student['id']} | Name: {student['name']} | Age: {student['age']} | Course: {student['course']}"
            )

    def search_student(self):
        search_id = input("Enter Student ID to search: ")

        for student in self.students:
            if student["id"] == search_id:
                print(student)
                return

        print("Student not found")

    def update_student(self):
        update_id = input("Enter Student ID to update: ")

        for student in self.students:
            if student["id"] == update_id:
                student["name"] = input("New Name: ")
                student["age"] = int(input("New Age: "))
                student["course"] = input("New Course: ")

                self.save_students()
                print("Student updated")
                return

        print("Student not found")

    def delete_student(self):
        delete_id = input("Enter Student ID to delete: ")

        for student in self.students:
            if student["id"] == delete_id:
                self.students.remove(student)
                self.save_students()
                print("Student deleted")
                return

        print("Student not found")


manager = StudentManager()

while True:

    print("\n===== Student Management System =====")
    print("1 Add Student")
    print("2 View Students")
    print("3 Search Student")
    print("4 Update Student")
    print("5 Delete Student")
    print("6 Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        manager.add_student()

    elif choice == "2":
        manager.view_students()

    elif choice == "3":
        manager.search_student()

    elif choice == "4":
        manager.update_student()

    elif choice == "5":
        manager.delete_student()

    elif choice == "6":
        print("Program Closed")
        break

    else:
        print("Invalid choice")