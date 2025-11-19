import json
import os

DATA_FILE = "students.json"


class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.grade = grade

    def to_dict(self):
        return {
            "id": self.student_id,
            "name": self.name,
            "grade": self.grade
        }


class StudentManager:
    def __init__(self):
        self.students = []
        self.load_data()

    def load_data(self):
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, "r") as f:
                data = json.load(f)
                for item in data:
                    self.students.append(Student(
                        item["id"], item["name"], item["grade"]
                    ))

    def save_data(self):
        with open(DATA_FILE, "w") as f:
            json.dump([s.to_dict() for s in self.students], f, indent=4)

    def add_student(self, student):
        if any(s.student_id == student.student_id for s in self.students):
            print("Error: Student ID already exists!")
            return
        self.students.append(student)
        self.save_data()
        print("Student added successfully!")

    def update_student(self, student_id, name=None, grade=None):
        for s in self.students:
            if s.student_id == student_id:
                if name:
                    s.name = name
                if grade:
                    s.grade = grade
                self.save_data()
                print("Student updated successfully!")
                return
        print("Error: Student not found!")

    def delete_student(self, student_id):
        for s in self.students:
            if s.student_id == student_id:
                self.students.remove(s)
                self.save_data()
                print("Student deleted successfully!")
                return
        print("Error: Student not found!")

    def list_students(self):
        if not self.students:
            print("No students found.")
            return

        print("\n--- Student Records ---")
        print(f"{'ID':<10}{'Name':<20}{'Grade':<10}")
        print("-" * 40)
        for s in self.students:
            print(f"{s.student_id:<10}{s.name:<20}{s.grade:<10}")
        print()


def main():
    manager = StudentManager()

    while True:
        print("\n--- Student Management System ---")
        print("1. Add Student")
        print("2. Update Student")
        print("3. Delete Student")
        print("4. List Students")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            student_id = input("Enter ID: ")
            name = input("Enter Name: ")
            grade = input("Enter Grade: ")
            manager.add_student(Student(student_id, name, grade))

        elif choice == "2":
            student_id = input("Enter ID to update: ")
            name = input("New Name (leave blank to skip): ")
            grade = input("New Grade (leave blank to skip): ")
            manager.update_student(student_id, name or None, grade or None)

        elif choice == "3":
            student_id = input("Enter ID to delete: ")
            manager.delete_student(student_id)

        elif choice == "4":
            manager.list_students()

        elif choice == "5":
            print("Exiting...")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
