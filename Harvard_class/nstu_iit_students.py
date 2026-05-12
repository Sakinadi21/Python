class Student:
    def __init__(self, roll, name, dept, cgpa):
        self.roll = roll
        self.name = name
        self.dept = dept
        self.cgpa = cgpa

    def __str__(self):
        return f"Roll: {self.roll} | Name: {self.name} | Dept: {self.dept} | CGPA: {self.cgpa}"

class NSTUIIT:
    def __init__(self):
        self.students = {}

    def add_student(self):
        roll = input("Enter roll number: ")
        if roll in self.students:
            print("Student already exists with this roll number!")
            return
        name = input("Enter student name: ")
        dept = input("Enter department (e.g. SE, EEE, CE): ")
        try:
            cgpa = float(input("Enter CGPA: "))
            if cgpa < 0 or cgpa > 4.0:
                print("CGPA must be between 0 and 4.0")
                return
        except ValueError:
            print("Invalid CGPA input.")
            return

        self.students[roll] = Student(roll, name, dept.upper(), cgpa)
        print("Student added successfully.")

    def list_students(self):
        if not self.students:
            print("No students registered yet.")
            return
        print("\n--- NSTU IIT Student List ---")
        for s in self.students.values():
            print(s)

    def search_student(self):
        roll = input("Enter roll number to search: ")
        student = self.students.get(roll)
        if student:
            print("Student found:")
            print(student)
        else:
            print("No student found with this roll number.")

    def remove_student(self):
        roll = input("Enter roll number to remove: ")
        if roll in self.students:
            del self.students[roll]
            print("Student removed.")
        else:
            print("No student found with this roll number.")

def main():
    system = NSTUIIT()

    while True:
        print("\nNSTU IIT Student Management")
        print("1. Add Student")
        print("2. List Students")
        print("3. Search Student")
        print("4. Remove Student")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == '1':
            system.add_student()
        elif choice == '2':
            system.list_students()
        elif choice == '3':
            system.search_student()
        elif choice == '4':
            system.remove_student()
        elif choice == '5':
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1-5.")

if __name__ == "__main__":
    main()
