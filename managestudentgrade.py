# Student Grade Manager using Lists and Tuples

def display_students(students):
    print("\n--- Student Grades ---")
    if not students:
        print("No student records found.")
    else:
        for i, (name, grade) in enumerate(students, start=1):
            print(f"{i}. {name} - Grade: {grade}")
    print("-----------------------\n")

def add_student(students):
    name = input("Enter student name: ").strip()
    grade = input("Enter student grade: ").strip()
    students.append((name, grade))
    print(f" Added {name} with grade {grade}\n")

def search_student(students):
    name = input("Enter student name to search: ").strip()
    found = False
    for s_name, s_grade in students:
        if s_name.lower() == name.lower():
            print(f" Found: {s_name} - Grade: {s_grade}")
            found = True
            break
    if not found:
        print(" Student not found.\n")

def update_grade(students):
    name = input("Enter student name to update: ").strip()
    for i, (s_name, s_grade) in enumerate(students):
        if s_name.lower() == name.lower():
            new_grade = input(f"Enter new grade for {s_name}: ").strip()
            students[i] = (s_name, new_grade)  # Update tuple in list
            print(f" Updated {s_name}'s grade to {new_grade}\n")
            return
    print(" Student not found.\n")

def delete_student(students):
    name = input("Enter student name to delete: ").strip()
    for i, (s_name, s_grade) in enumerate(students):
        if s_name.lower() == name.lower():
            students.pop(i)
            print(f" Deleted {s_name}'s record.\n")
            return
    print(" Student not found.\n")

def main():
    students = []  # list of tuples (name, grade)
    while True:
        print("===== Student Grade Manager =====")
        print("1. Add Student")
        print("2. Display Students")
        print("3. Search Student")
        print("4. Update Grade")
        print("5. Delete Student")
        print("6. Exit")
        choice = input("Enter your choice (1-6): ").strip()

        if choice == '1':
            add_student(students)
        elif choice == '2':
            display_students(students)
        elif choice == '3':
            search_student(students)
        elif choice == '4':
            update_grade(students)
        elif choice == '5':
            delete_student(students)
        elif choice == '6':
            print(" Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice! Please enter a number from 1-6.\n")

# Run the program
if __name__ == "__main__":
    main()
