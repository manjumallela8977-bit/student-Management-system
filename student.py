
students = []

# Add Student Function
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


# View Student Function
def view_students():

    print("\nStudent Details:")

    for student in students:
        print("--------------------")
        print("Name:", student["Name"])
        print("Roll Number:", student["Roll Number"])
        print("Branch:", student["Branch"])


# Function Calling
add_student()
add_student()

view_students()
