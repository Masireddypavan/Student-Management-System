
students = {}

def add_student():
    roll = input("Enter Roll Number: ")
    if roll in students:
        print("Student already exists!")
        return
    name = input("Enter Name: ")
    branch = input("Enter Branch: ")
    marks = input("Enter Marks: ")

    students[roll] = {
        "Name": name,
        "Branch": branch,
        "Marks": marks
    }
    print("Student added successfully!")

def view_students():
    if not students:
        print("No student records found.")
        return
    print("\n--- Student List ---")
    for roll, details in students.items():
        print(f"Roll: {roll}, Name: {details['Name']}, "
              f"Branch: {details['Branch']}, Marks: {details['Marks']}")

def update_student():
    roll = input("Enter Roll Number to update: ")
    if roll not in students:
        print("Student not found!")
        return
    students[roll]["Marks"] = input("Enter new Marks: ")
    print("Student updated successfully!")

def delete_student():
    roll = input("Enter Roll Number to delete: ")
    if roll in students:
        del students[roll]
        print("Student deleted successfully!")
    else:
        print("Student not found!")

while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        update_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        print("Thank you! Exiting program.")
        break
    else:
        print("Invalid choice! Try again.")