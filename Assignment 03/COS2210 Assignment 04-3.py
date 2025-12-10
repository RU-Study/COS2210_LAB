student_db = dict()

def add_student():
    id = input("Enter Student ID: ")
    
    if id in student_db:
        print("Error: Student ID already exists.")
        return

    student_db[id] = input("Enter Full Name: ")
    
    print("Student added successfully.")

def view_student():
    id = input("Enter Student ID to view: ")
    data = student_db.get(id, 404)
    
    if data == 404:
        print("Error: Student ID not Found.")
        return

    print(f"Result: {data}")
    
def update_student():
    id = input("Enter Student ID to update: ")
    
    if id not in student_db:
        print("Error: Student ID not Found.")
        return

    student_db[id] = input("Enter new Full Name: ")
    
    print("Student data updated successfully.")

def delete_student():
    id = input("Enter Student ID to delete: ")
    
    if id not in student_db:
        print("Error: Student ID not Found.")
        return

    del student_db[id]
    print("Student data deleted successfully.")    

def show_students():
    print("\n--- All Students ---")
    
    for id, name in student_db.items():
        print(f"ID: {id}, Name: {name}")
    
    print("--------------------")

while True:
    print("""
--- Student Profile Management ---
1. Add Student
2. View Student
3. Update Student
4. Delete Student
5. View All Students
6. Exit
----------------------------------
    """)

    selected_menu = int(input("Please choose an option: "))
    
    match selected_menu:
        case 1: 
            add_student()
        
        case 2:
            view_student()
        
        case 3:
            update_student()
        
        case 4:
            delete_student()
        
        case 5:
            show_students()
        
        case 6:
            print("Exit program. Goodbye!") 
            break

        case _: 
            print("Invalid option. Please try again.")
    
    print("\n----------------------------------")