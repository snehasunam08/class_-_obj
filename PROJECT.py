students = []  #global empty list to store all students

#1. VIEW STUDENTS
def view_students(): #2 cases= 1st empty cs add gareko chaina & 2nd add ko after show garda
    print("\n - - - -STUDENT LIST - - - -")  #\n newline character for spacing

    if len(students) == 0:
        print("No students yet!")
        return  #stops function immediately

    for student in students:
        print("Id      :", student ["Id"])
        print("Name    :", student ["Name"])
        print("Age     :", student ["Age"])
        print("Address :", student ["Address"])
        print("--------------------------------")

#2. ADD STUDENT 
def add_student():
    print("\n - - - -STUDENT LIST - - - -")
try:
        Id=int(input("Enter Id of student:"))
except ValueError:
        print("enter valid id")
for Id in students: 
        Name=input("Enter the name:")
        Age=(input("Enter the age:"))
        Address=input("Enter the address:")

new_student={
        "Id": Id, 
        "Name": Name,
        "Age": Age,
        "Address": Address
    }

students.append(new_student)
print("Student Added Successfully.")  # add 1 element at the end of the list. If we use append permanent storage.

#3. EDIT STUDENT
def edit_student():
    print("\n - - - -EDIT STUDENT - - - -")
    Id = int(input("Enter ID to edit: "))
    found = None
    for student in students:
        if student["Id"] == Id:
            found = student
            break
    if found == None:
        print("Not found!")
        return
    found["Name"]    = input("New Name: ")
    found["Age"]     = int(input("New Age: "))
    found["Address"] = input("New Address: ")
    print("Updated!")


#4. DELETE STUDENTS

def delete_student():
    print("\n - - - - DELETE STUDENT  - - - -") 
    Id = int(input("Enter ID to delete: "))
    found = None
    for student in students:
        if student["Id"] == Id:
            found = student
            break
    if found == None:
        print("Not found!")
        return
    students.remove(found)
    print("Deleted!")


#5. SEARCH STUDENTS
def search_students():
    print("\n - - - -SEARCH STUDENT - - - -") 
    Name = input("Enter name to search: ") 
    found = False                     # assume not found
    for student in students:
        if "Name" in student and  Name.lower() in student["Name"].lower():
            print("Found! ID:",student["Id"])
            print ("Name:", student["Name"]) 
            print("Age:", student["Age"])
            print("Address:",student["Address"])
            found = True                 # mark as found

    if not found:                           # runs AFTER the loop
            print("No students found!")       


while True:  # Loop forever until we break
    print("\n * * * * * * * * * * * * * *")
    print("  Student Management System  ")
    print(" * * * * *  * * * * * * * * ")
    print("1. View Students")
    print("2. Add Student")
    print("3. Edit Student")
    print("4. Delete Student")
    print("5. Search Student")
    print("6. Exit")

    
    choice = input("Choose (1-6): ")
    
    if choice == '1':
        view_students()
    elif choice == '2':
        add_student()
    elif choice == '3':
        edit_student()
    elif choice == '4':
        delete_student()
    elif choice == '5':
        search_students()
    elif choice == '6':
        print("Program ended.")
        break  # Exit loop
    else:
        print("Wrong choice!")

