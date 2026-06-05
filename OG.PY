# original from where i have code copied and it worked.
students = []

def view_students():
    if len(students) == 0:
        print("No students yet!")
        return
    for student in students:
        print("ID:", student["id"], "| Name:", student["name"], "| Age:", student["age"], "| Address:", student["address"])

def add_student():
    sid     = int(input("Enter ID: "))
    name    = input("Enter Name: ")
    age     = int(input("Enter Age: "))
    address = input("Enter Address: ")
    students.append({"id": sid, "name": name, "age": age, "address": address})
    print("Student added!")

def edit_student():
    sid = int(input("Enter ID to edit: "))
    found = None
    for student in students:
        if student["id"] == sid:
            found = student
            break
    if found == None:
        print("Not found!")
        return
    found["name"]    = input("New Name: ")
    found["age"]     = int(input("New Age: "))
    found["address"] = input("New Address: ")
    print("Updated!")

def delete_student():
    sid = int(input("Enter ID to delete: "))
    found = None
    for student in students:
        if student["id"] == sid:
            found = student
            break
    if found == None:
        print("Not found!")
        return
    students.remove(found)
    print("Deleted!")

def search_student():
    name = input("Enter name to search: ")#student["name"].lower=name.low
    for student in students:
        if name.lower() in student["name"].lower():
            print("Found! ID:", student["id"], "| Name:", student["name"], "| Age:", student["age"])

while True:
    print("\n1. View  2. Add  3. Edit  4. Delete  5. Search  6. Exit")
    choice = input("Choose: ")
    if   choice == "1": view_students()
    elif choice == "2": add_student()
    elif choice == "3": edit_student()
    elif choice == "4": delete_student()
    elif choice == "5": search_student()
    elif choice == "6": break
    else: print("Wrong choice!")