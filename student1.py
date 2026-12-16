
students = []

def add_student():
    name = input("Enter student name: ")
    roll_no = input("Enter roll number: ")
    branch = input("Enter branch: ")

    student = {
        "Name": name,
        "Roll Number": roll_no,
        "Branch": branch
    }

    students.append(student)
    print("Student added successfully!")


def view_students():
    print("\n--- Student Details ---")

    if len(students) == 0:
        print("No students found")

    else:
        for student in students:
            print(student)


while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")
