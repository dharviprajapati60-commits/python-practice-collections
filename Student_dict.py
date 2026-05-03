students = {}

while True:
    print("\n--- Student Record System ---")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Exit")

    choice = input("Enter your choice: ")

   
    if choice == '1':
        roll = input("Enter Roll Number: ")
        name = input("Enter Name: ")
        marks = input("Enter Marks: ")

        students[roll] = {
            "name": name,
            "marks": marks
        }
        print("Student added successfully!")

   
    elif choice == '2':
        if students:
            print("\nAll Students:")
            for roll, data in students.items():
                print(f"Roll: {roll}, Name:{data['name']}, Marks:{data['marks']}")
        else:
            print("No records found.")

    
    elif choice == '3':
        roll = input("Enter Roll Number to search: ")
        if roll in students:
            data = students[roll]
            print(f"Found -> Name: {data['name']}, Marks: {data['marks']}")
        else:
            print("Student not found.")

   
    elif choice== '4':
        print("Exiting program...")
        break

    else:
        print("Invalid choice! Try again.")