class Student:
    """
    Represents a single student record with a name, roll number, and marks.
    """
    def __init__(self, name: str, roll_number: str, marks: dict):
        self.name = name
        self.roll_number = roll_number
        self.marks = marks 

    def get_average_mark(self):
        if not self.marks:
            return 0.0
        total_marks = sum(self.marks.values())
        return total_marks / len(self.marks)

    def to_csv_row(self) -> dict:
        """
        Converts the Student object into a dictionary suitable for CSV writing.
        """
        row = {
            "name": self.name,
            "roll_number": self.roll_number,
        }
        row.update(self.marks)
        return row

    def from_csv_row(row: dict):
        """
        Creates a Student object from a row dictionary read from CSV.
        """
        CORE_FIELDS = {"name", "roll_number"}
        
        marks = {}
        for key, value in row.items():
            if key not in CORE_FIELDS and value:
                try:
                    marks[key] = float(value)
                except ValueError:
                    continue

        student = Student(
            name=row["name"],
            roll_number=row["roll_number"],
            marks=marks
        )
        return student

    def __str__(self):
        """User-friendly string representation of the student."""
        marks_display = ", ".join([f"{sub}: {score}" for sub, score in self.marks.items()])
        if not marks_display:
            marks_display = "No marks recorded."
            
        return (f"Name: {self.name} (Roll: {self.roll_number})\n"
                f"  Marks: {{{marks_display}}}\n"
                f"  Avg: {self.get_average_mark():.2f}")

    def __repr__(self):
        """Debugging representation."""
        return f"Student(name='{self.name}', roll_number='{self.roll_number}')"