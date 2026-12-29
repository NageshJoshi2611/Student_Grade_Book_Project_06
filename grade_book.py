"""Student Grade Book - InternCircle Project 06."""

def grade_for(average):
    """Convert an average into a letter grade."""
    for minimum, letter in ((90, "A"), (80, "B"), (70, "C"), (60, "D")):
        if average >= minimum:
            return letter
    return "F"


class Student:
    """Store one student's marks and calculate results."""

    def __init__(self, name, roll):
        """Create a student with an empty marks dictionary."""
        self.name = name
        self.roll = roll
        self.marks = {}

    def set_mark(self, subject, value):
        """Set a mark between 0 and 100."""
        if not 0 <= value <= 100:
            raise ValueError("Marks must be between 0 and 100")
        self.marks[subject] = value

    def average(self):
        """Return the mean mark, or zero when no marks exist."""
        return sum(self.marks.values()) / len(self.marks) if self.marks else 0

    def grade(self):
        """Return the grade for the student's average."""
        return grade_for(self.average())

    def passed(self):
        """Require at least 40 in every subject."""
        return bool(self.marks) and all(v >= 40 for v in self.marks.values())

    def report(self):
        """Return a formatted report card."""
        lines = [f"REPORT CARD | {self.name} | Roll: {self.roll}", "-" * 40]
        for subject, mark in self.marks.items():
            lines.append(f"{subject:<18} {mark:>6.1f}")
        lines.extend([f"Average: {self.average():.2f}", f"Grade: {self.grade()}",
                      f"Result: {'PASS' if self.passed() else 'FAIL'}"])
        return "\n".join(lines)


class GradeBook:
    """Manage students and class-level results."""

    def __init__(self):
        """Create an empty grade book."""
        self.students = []

    def add_student(self, student):
        """Add a student with a unique roll number."""
        if self.find(student.roll) is not None:
            raise ValueError("Duplicate roll number")
        self.students.append(student)

    def find(self, roll):
        """Find a student by roll number."""
        return next((s for s in self.students if s.roll == roll), None)

    def top_student(self):
        """Return the highest-average student, or None if empty."""
        return max(self.students, key=lambda s: s.average(), default=None)

    def summary(self):
        """Return class statistics and the top performer."""
        if not self.students:
            return "No students in the grade book."
        averages = [s.average() for s in self.students]
        top = self.top_student()
        return ("CLASS SUMMARY\n" + "-" * 40 +
                f"\nTotal students: {len(averages)}"
                f"\nClass average: {sum(averages)/len(averages):.2f}"
                f"\nHighest average: {max(averages):.2f}"
                f"\nLowest average: {min(averages):.2f}"
                f"\nPassed: {sum(s.passed() for s in self.students)}"
                f"\nTop performer: {top.name} (Roll {top.roll})")


def sample_book():
    """Build a grade book using fictional sample data."""
    book = GradeBook()
    subjects = ["Python", "Database", "Networking", "Web Development"]
    records = [
        ("Asha Mehta", 1, [92, 94, 90, 88]),
        ("Rohan Patil", 2, [81, 85, 79, 83]),
        ("Neha Shah", 3, [74, 78, 72, 76]),
        ("Arjun Rao", 4, [65, 68, 62, 65]),
        ("Diya Joshi", 5, [55, 58, 52, 55]),
        ("Kabir Das", 6, [70, 39, 66, 65]),
    ]
    for name, roll, marks in records:
        student = Student(name, roll)
        for subject, mark in zip(subjects, marks):
            student.set_mark(subject, mark)
        book.add_student(student)
    return book


def main():
    """Print all report cards and the class summary."""
    book = sample_book()
    for student in book.students:
        print(student.report())
        print()
    print(book.summary())


if __name__ == "__main__":
    main()
