
'''NAME : MAHALAKSHMI B , USN:KUB24EE015 , DATE : 28-8-26'''
students = []

def add_student():
    roll = int(input("Enter Roll No: "))
    name = input("Enter Name: ")
    marks = int(input("Enter Marks: "))

    student = {
        "roll": roll,
        "name": name,
        "marks": marks
    }

    students.append(student)
    print("Student added successfully")


def display_students():
    for student in students:
        print("Roll No:", student["roll"])
        print("Name:", student["name"])
        print("Marks:", student["marks"])
        print("----------------")


def search_student():
    roll = int(input("Enter Roll No to search: "))

    for student in students:
        if student["roll"] == roll:
            print("Student Found")
            print("Name:", student["name"])
            print("Marks:", student["marks"])
            return

    print("Student not found")


while True:
    print("\n1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        add_student()
    elif choice == 2:
        display_students()
    elif choice == 3:
        search_student()
    elif choice == 4:
        break
    else:
        print("Invalid choice")