# Student Grade Book — Project 06

Author: Manali Jagtap  
InternCircle | Python Programming

## Overview
An object-oriented grade book for six fictional students and four subjects. It produces individual report cards and a class summary.

## Requirements
Python 3.10 or newer. No third-party libraries are required.

## Run
Open this folder in VS Code and open Terminal. Run:
```powershell
python grade_book.py
```
If `python` is not recognized, try `py -3.12 grade_book.py` if the Python launcher is installed.

## Tests
```powershell
python test_grade_book.py
```
Expected: `All tests passed.`

## Grading
Average >= 90: A; >= 80: B; >= 70: C; >= 60: D; otherwise F.
Pass requires at least 40 in every recorded subject. A student can have a passing grade average but fail a subject. Empty marks are treated as not passed.

## Files
- `grade_book.py`: Student and GradeBook classes, sample data, and reports.
- `test_grade_book.py`: Assertion tests.
- `sample_report.txt`: Generated sample report cards and class summary.
- `DESIGN_NOTE.md`: Design decision.

## Sample summary
```
CLASS SUMMARY
----------------------------------------
Total students: 6
Class average: 71.33
Highest average: 91.00
Lowest average: 55.00
Passed: 5
Top performer: Asha Mehta (Roll 1)\n```\n