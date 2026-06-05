# ============================================
# Student Management System
# A beginner-friendly Python project
# ============================================

# This is our in-memory storage — a list that holds all student dictionaries
students = []


# ── 1. VIEW STUDENTS ──────────────────────────────────────────────────────────
def view_students():
    # Check if the list is empty
    if len(students) == 0:
        print("\nNo students found.")
        return

    # Print a simple table header
    print("\n" + "-" * 55)
    print(f"{'ID':<6} {'Name':<20} {'Age':<6} {'Address'}")
    print("-" * 55)

    # Loop through each student and print their details
    for student in students:
        print(f"{student['id']:<6} {student['name']:<20} {student['age']:<6} {student['address']}")

    print("-" * 55)


# ── 2. ADD STUDENT ────────────────────────────────────────────────────────────
def add_student():
    print("\n-- Add New Student --")

    # Get input from the user
    student_id = int(input("Enter ID     : "))
    name       = input("Enter Name   : ")
    age        = int(input("Enter Age    : "))
    address    = input("Enter Address: ")

    # Create a dictionary for this student
    new_student = {
        "id"     : student_id,
        "name"   : name,
        "age"    : age,
        "address": address
    }

    # Add the dictionary to our students list
    students.append(new_student)
    print("Student added successfully.")


# ── 3. EDIT STUDENT ───────────────────────────────────────────────────────────
def edit_student():
    print("\n-- Edit Student --")

    student_id = int(input("Enter the ID of the student to edit: "))

    # Search for the student with the given ID
    found_student = None
    for student in students:
        if student["id"] == student_id:
            found_student = student
            break  # Stop looping once we find the student

    # If no student was found, let the user know
    if found_student is None:
        print("Student not found.")
        return

    print(f"\nEditing student: {found_student['name']}")
    print("(Press Enter to keep the current value)\n")

    # Ask for new values — if user just presses Enter, keep the old value
    new_name = input(f"Name [{found_student['name']}]: ")
    if new_name != "":
        found_student["name"] = new_name

    new_age = input(f"Age [{found_student['age']}]: ")
    if new_age != "":
        found_student["age"] = int(new_age)

    new_address = input(f"Address [{found_student['address']}]: ")
    if new_address != "":
        found_student["address"] = new_address

    print("Student updated successfully.")


# ── 4. DELETE STUDENT ─────────────────────────────────────────────────────────
def delete_student():
    print("\n-- Delete Student --")

    student_id = int(input("Enter the ID of the student to delete: "))

    # Search for the student with the given ID
    found_student = None
    for student in students:
        if student["id"] == student_id:
            found_student = student
            break

    if found_student is None:
        print("Student not found.")
        return

    # Ask the user to confirm before deleting
    confirm = input(f"Are you sure you want to delete '{found_student['name']}'? (yes/no): ")

    if confirm.lower() == "yes":
        students.remove(found_student)
        print("Student deleted successfully.")
    else:
        print("Deletion cancelled.")


# ── 5. SEARCH STUDENT ─────────────────────────────────────────────────────────
def search_student():
    print("\n-- Search Student --")
    print("1. Search by ID")
    print("2. Search by Name")

    choice = input("Choose an option: ")

    if choice == "1":
        student_id = int(input("Enter ID to search: "))

        # Look for a student whose ID matches
        for student in students:
            if student["id"] == student_id:
                print("\nStudent found:")
                print(f"  ID      : {student['id']}")
                print(f"  Name    : {student['name']}")
                print(f"  Age     : {student['age']}")
                print(f"  Address : {student['address']}")
                return  # Exit the function after finding the student

        print("No student found with that ID.")

    elif choice == "2":
        search_name = input("Enter Name (or part of name) to search: ")

        # Collect all students whose name contains the search text
        # .lower() makes the search case-insensitive
        

        if len(results) == 0:
            print("No students found with that name.")results = []  
        for student in students:
            if search_name.lower() in student["name"].lower():
                results.append(student)   
        else:
            print(f"\n{len(results)} student(s) found:")
            print("-" * 55)
            print(f"{'ID':<6} {'Name':<20} {'Age':<6} {'Address'}")
            print("-" * 55)
            for student in results:
                print(f"{student['id']:<6} {student['name']:<20} {student['age']:<6} {student['address']}")
            print("-" * 55)

    else:
        print("Invalid option.")


# ── MAIN PROGRAM ──────────────────────────────────────────────────────────────
# This is where the program starts running.
# The while loop keeps showing the menu until the user chooses Exit.

while True:
    # Display the main menu
    print("\n=============================")
    print("  Student Management System  ")
    print("=============================")
    print("1. View Students")
    print("2. Add Student")
    print("3. Edit Student")
    print("4. Delete Student")
    print("5. Search Student")
    print("6. Exit")
    print("=============================")

    choice = input("Choose an option (1-6): ")

    # Call the matching function based on user's choice
    if choice == "1":
        view_students()
    elif choice == "2":
        add_student()
    elif choice == "3":
        edit_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        search_student()
    elif choice == "6":
        print("\nGoodbye! Exiting the program.")
        break  # Exit the while loop, ending the program
    else:
        print("Invalid choice. Please enter a number between 1 and 6.")