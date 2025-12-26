import csv
import os
import re 
from student import Student

CORE_FIELDNAMES = ["name", "roll_number"]

def validate_name(name: str) -> bool:
    if re.fullmatch(r"^[a-zA-Z\s'-]+$", name):
        return True
    return False

def save_students(filepath: str, students: list[Student]):
    if not students:
        print(f"\n No records to save to {filepath}.")
        return True
        
    print(f"\n Attempting to save {len(students)} records to {filepath}...")
    
    all_subjects = set()
    for student in students:
        all_subjects.update(student.marks.keys())

    fieldnames = CORE_FIELDNAMES + sorted(list(all_subjects))
    
    try:
        with open(filepath, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            for student in students:
                writer.writerow(student.to_csv_row())
        
        print(f" Data successfully saved to {filepath}.")
        return True
    except Exception as e:
        print(f" Failed to save data to CSV: {e}")
        return False

def load_students(filepath: str) -> list[Student]:
    students = []    
    if not os.path.exists(filepath):
        print(f" File '{filepath}' not found. Starting with an empty record list.")
        return students
    print(f"\n Attempting to load records from {filepath}...")
    try:
        with open(filepath, 'r', newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            
            if not reader.fieldnames or CORE_FIELDNAMES[0] not in reader.fieldnames:
                print(f"CSV file '{filepath}' appears empty or corrupt. Starting fresh.")
                return students

            for row in reader:
                try:
                    student = Student.from_csv_row(row)
                    students.append(student)
                except Exception as e:
                    print(f" Skipping corrupted record: {row.get('name', 'Unknown')}. Error: {e}")

        print(f" Loaded {len(students)} records from {filepath}.")
    except Exception as e:
        print(f" An unexpected error occurred during file load: {e}")
        students = []

    return students

def safe_float_input(prompt: str) -> float | None:
    while True:
        try:
            value = input(prompt).strip()
            if not value:
                return None
            return float(value)
        except ValueError:
            print(" Please enter a valid number.")

def get_marks_input() -> dict:
    marks = {}
    print("\nEnter marks for the student.")
    
    while True:
        subject = input("Enter subject name (or if completed type 'done'): ").strip()
        if subject.lower() == 'done':
            break
        if not subject:
            continue
            
        score = safe_float_input(f"Enter marks for {subject}: ")
        if score is not None:
            marks[subject] = score
    
    return marks