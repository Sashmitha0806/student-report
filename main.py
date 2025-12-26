from student import Student
from utils import save_students, load_students, safe_float_input, get_marks_input, validate_name 
import os

DATA_FILE = "students.csv"

student_records: list[Student] = []

def add_student():
    """Feature 1: Adds a new student record with name validation."""
    print("\n--- Add New Student ---")
    while True:
        name = input("Enter student name (Letters and spaces only): ").strip()
        if not name:
            print(" Name cannot be empty.")
            return
        if not validate_name(name):
            print(" Name must contain only letters, spaces and full stop. Please re-enter.")
        else:
            break

    while True:
        roll_number = input("Enter roll number (must be unique): ").strip()
        if not roll_number:
            print(" Roll number cannot be empty.")
            return
        if any(s.roll_number == roll_number for s in student_records):
            print(f" Roll number '{roll_number}' already exists. Please enter a unique one.")
        else:
            break
            
    marks = get_marks_input()

    new_student = Student(name, roll_number, marks)
    student_records.append(new_student)
    print(f"\n Student '{name}' added with Roll No. {roll_number} in the record.")


def view_all_students():
    """Feature 2: Displays all student records."""
    print("\n--- All Student Records ---")
    if not student_records:
        print("No student records found.")
        return
        
    for i, student in enumerate(student_records, 1):
        print(f"\n[{i}] {student}")
    print(f"\nTotal records: {len(student_records)}")


def search_student():
    """Feature 3: Searches for a student by name or roll number."""
    print("\n--- Search Student ---")
    query = input("Enter student name or roll number to search: ").strip().lower()
    if not query:
        print("Search query cannot be empty.")
        return
    results = [
        s for s in student_records 
        if query in s.name.lower() or query == s.roll_number.lower()
    ]
    
    if not results:
        print(f"\nNo students found matching '{query}'.")
        return

    print(f"\n--- Search Results ({len(results)} found) ---")
    for i, student in enumerate(results, 1):
        print(f"\n[{i}] {student}")


def update_student_marks():
    """Feature 4: Updates marks for an existing student."""
    print("\n--- Update Student Marks ---")
    roll_number = input("Enter the Roll Number of the student to update: ").strip()
    
    student_to_update = next((s for s in student_records if s.roll_number == roll_number), None)
    
    if not student_to_update:
        print(f"\n No student found with Roll Number: {roll_number}")
        return

    print(f"\nFound student: {student_to_update.name}")
    print(f"Current Marks: {student_to_update.marks}")

    new_marks = get_marks_input()
    
    if not new_marks:
        print(" No new marks entered. Update aborted.")
        return

    student_to_update.marks.update(new_marks)
    
    print(f"\n Marks updated for {student_to_update.name}. New total record:")
    print(student_to_update)


def calculate_class_average():
    """Feature 5: Calculates the average mark across all students."""
    print("\n--- Calculate Class Average ---")
    if not student_records:
        print("Cannot calculate average: No student records found.")
        return
        
    total_avg = 0.0
    valid_students = 0
    
    for student in student_records:
        if student.marks: 
            total_avg += student.get_average_mark()
            valid_students += 1
            
    if valid_students == 0:
        print("No such students have recorded marks to calculate a class average.")
        return
        
    class_average = total_avg / valid_students
    
    print(f"\nTotal number of students with marks: {valid_students}")
    print(f"** Class Average Mark: {class_average:.2f} **")


def save_data():
    """Feature 6: Saves the current state to the CSV file."""
    save_students(DATA_FILE, student_records)

def load_data():
    """Feature 6: Loads data from the CSV file."""
    global student_records
    student_records = load_students(DATA_FILE)
    print(f"Current in-memory records: {len(student_records)}")


def display_menu():
    """Displays the main menu options."""
    print("                     ==============================================")
    print("                         Student Records Management System")
    print("                     ==============================================")
    print("1. Add New Student")
    print("2. View All Students")
    print("3. Search Student (Name/Roll No)")
    print("4. Update Student Marks")
    print("5. Calculate Class Average")
    print("6. Save Data to CSV")
    print("7. Load Data from CSV")
    print("0. Exit")
    print("----------------------------------------------")


def main():
    """Initializes the system and runs the main loop."""
    print("Welcome to the Student Records Management System.")
    
    load_data()

    while True:
        display_menu()
        choice = input("Enter your choice (0-7): ").strip()

        if choice == '1':
            add_student()
        elif choice == '2':
            view_all_students()
        elif choice == '3':
            search_student()
        elif choice == '4':
            update_student_marks()
        elif choice == '5':
            calculate_class_average()
        elif choice == '6':
            save_data()
        elif choice == '7':
            load_data()
        elif choice == '0':
            print("\nExiting the system. Remember to save your data!")
            break
        else:
            print(" Invalid choice. Please try again.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nApplication interrupted by user (Ctrl+C). Goodbye!")