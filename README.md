# Student Performance Analysis — Professional Portfolio Project

## Overview
A beginner-friendly data analytics project that explores student marks, attendance and study hours using Python and Excel.

**Dataset:** Synthetic sample data (100 student records). It is not real student information.

## Objectives
- Clean missing and duplicate data.
- Calculate total and average marks, grades and pass/fail results.
- Compare Mathematics, Science and English.
- Explore attendance and study-hour patterns.
- Produce an Excel report and visualizations.

## Tools
Python, Pandas, NumPy, Matplotlib, Seaborn, Excel.

## Folder structure
```text
Professional_Student_Performance_Analysis/
├── dataset/student_data.csv
├── output/                         # generated files
├── docs/                           # project documentation
├── student_analysis.py
├── requirements.txt
└── README.md
```

## Run on Windows (VS Code terminal)
Open this folder in VS Code, then run:

```powershell
python -m pip install -r requirements.txt
python student_analysis.py
```

If `python` is not recognized, try `py` instead.

## Output
The program creates:
- `output/cleaned_student_data.csv`
- `output/Student_Performance_Professional_Report.xlsx`
- `output/subject_performance.png`
- `output/pass_fail_chart.png`
- `output/attendance_analysis.png`
- `output/grade_distribution.png`

## Business questions
1. What is the overall average mark?
2. Which subject has the highest average?
3. What percentage of students passed?
4. How do attendance and study hours relate to average marks?
5. How are students distributed across grades?

## Definitions
A student passes when they score at least 35 in **each** of the three subjects. Grades are assigned using the overall average: A+ (90+), A (80–89.99), B (70–79.99), C (60–69.99), D (50–59.99), F (below 50).

## Important
The included dataset is synthetic and intended for practice and portfolio demonstration. Interpret correlations as associations, not proof of causation.
