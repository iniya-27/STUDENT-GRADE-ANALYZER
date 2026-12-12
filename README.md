# Student Grade Analyzer (Python)

A command-line Python application that takes student marks as input, calculates totals and averages, assigns grades and ranks, determines pass/fail status, prints a performance report, exports it to CSV, and visualizes results with charts.

Built as part of **Module 01 – Week 1** of the Codomax Digital Solutions internship.

## Features

- Enter any number of subjects and students
- Input validation (marks must be a number between 0 and 100)
- Total and average marks per student
- Letter grade (A+ to F) and Pass/Fail status (fails if any subject is below 40)
- Student ranking
- Class report: class average, topper, lowest scorer, pass/fail count, subject-wise averages
- **Export** the report to `grade_report.csv`
- **Charts** (saved as `grade_charts.png`):
  - Average marks per student (red = fail)
  - Subject-wise class average
  - Grade distribution

## Concepts Used

Variables and data types, conditionals, loops, functions, lists, dictionaries, exception handling, file handling (CSV), and data visualization with matplotlib.

## Grading Scale

| Average  | Grade |
|----------|-------|
| 90+      | A+    |
| 80-89    | A     |
| 70-79    | B     |
| 60-69    | C     |
| 50-59    | D     |
| 40-49    | E     |
| Below 40 | F     |

## How to Run

1. Install Python 3.8 or later.
2. Clone this repository:
   ```
   git clone https://github.com/<your-username>/student-grade-analyzer.git
   cd student-grade-analyzer
   ```
3. Install the dependency:
   ```
   pip install -r requirements.txt
   ```
4. Run the program:
   ```
   python student_grade_analyzer.py
   ```

It also works in Google Colab: run `!pip install matplotlib`, then paste the code into a cell.

## Sample Output

```
======================================================================
                      STUDENT PERFORMANCE REPORT
======================================================================
Rank  Name              Total   Average   Grade    Status
----------------------------------------------------------------------
1     Meena             283.0     94.33      A+      PASS
2     Asha              255.0     85.00       A      PASS
3     Kiran             217.0     72.33       B      PASS
4     Latha             174.0     58.00       D      PASS
5     Ravi              143.0     47.67       E      FAIL
----------------------------------------------------------------------
Class average : 71.47
Topper        : Meena (94.33)
Lowest        : Ravi (47.67)
Pass / Fail   : 4 / 1
```

### Charts

![Dashboard](grade_charts.png)

## Project Structure

```
student-grade-analyzer/
├── student_grade_analyzer.py
├── requirements.txt
├── grade_charts.png
└── README.md
```

## Future Improvements

- Search for a student by name
- Build a simple GUI or web version

## Author

<Your Iniya> – [LinkedIn](https://www.linkedin.com/in/iniya-s-238280386/)
