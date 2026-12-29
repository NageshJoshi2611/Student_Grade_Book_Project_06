"""Basic assertion tests for the grade book."""
from grade_book import Student, GradeBook, grade_for, sample_book

def run_tests():
    """Check grades, validation, lookup and statistics."""
    s = Student("Test", 1)
    s.set_mark("Python", 100)
    assert s.grade() == "A"
    s.set_mark("Python", 39)
    assert not s.passed()
    try:
        s.set_mark("Python", 101)
    except ValueError:
        pass
    else:
        raise AssertionError("Invalid marks accepted")
    assert grade_for(80) == "B"
    assert grade_for(70) == "C"
    assert grade_for(60) == "D"
    assert grade_for(59) == "F"
    assert Student("Empty", 2).average() == 0
    assert not Student("Empty", 2).passed()
    assert GradeBook().top_student() is None
    book = sample_book()
    assert len(book.students) == 6
    assert book.find(1).name == "Asha Mehta"
    assert book.find(99) is None
    assert book.top_student().roll == 1
    assert sum(s.passed() for s in book.students) == 5
    print("All tests passed.")

if __name__ == "__main__":
    run_tests()
