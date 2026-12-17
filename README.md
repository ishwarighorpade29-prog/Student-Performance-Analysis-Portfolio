# Student Performance Analysis

**A Data Analytics Project using Python, Pandas, Excel and Data Visualization**

## Project Overview

The Student Performance Analysis project analyzes student academic performance using Python and Excel. The main objective is to understand students' performance in Mathematics, Science and English by examining marks, attendance, study hours, grades and pass/fail status.

This project demonstrates data cleaning, exploratory data analysis (EDA), statistical analysis and data visualization.

## Project Objectives

- Analyze student academic performance across different subjects.
- Identify average marks and attendance percentages.
- Calculate total marks, average marks and grades.
- Identify students who passed or failed.
- Understand the relationship between attendance and academic performance.
- Create charts and an Excel dashboard to present insights.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data analysis |
| Pandas | Data manipulation and cleaning |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Microsoft Excel | Dashboard and reporting |
| Git & GitHub | Version control and project hosting |

## Dataset Description

The project uses a sample synthetic dataset containing 100 student records.

The dataset includes:

- Student ID
- Student Name
- Gender
- Math Marks
- Science Marks
- English Marks
- Attendance
- Study Hours

**Note:** The dataset is synthetically generated for educational and portfolio purposes. It does not contain real student records.

## Data Cleaning and Analysis

The following operations are performed:

1. Load the student dataset using Pandas.
2. Identify and handle missing values.
3. Calculate total and average marks.
4. Assign grades based on average marks.
5. Calculate student pass/fail status.
6. Analyze subject-wise performance.
7. Generate summary statistics.
8. Create visualizations and Excel reports.

### Grading Criteria

| Average Marks | Grade |
|---|---|
| 90 and above | A+ |
| 80–89 | A |
| 70–79 | B |
| 60–69 | C |
| 50–59 | D |
| Below 50 | F |

**Passing Criteria:** A student must score at least 35 marks in each of the three subjects to pass.

## Key Performance Indicators (KPIs)

The Excel dashboard presents the following indicators:

| KPI | Result |
|---|---:|
| Total Students | 100 |
| Overall Average Marks | 63.48 |
| Average Attendance | 81.78% |
| Pass Percentage | 90% |

*These figures represent the generated sample dataset.*

## Project Visualizations

The project generates the following charts:

- Subject-wise Average Marks
- Student Pass/Fail Analysis
- Attendance Analysis
- Grade Distribution

## Project Folder Structure

```text
Student_Performance_Analysis/
│
├── dataset/
│   └── student_data.csv
│
├── output/
│   ├── cleaned_student_data.csv
│   ├── Student_Performance_Professional_Report.xlsx
│   ├── subject_performance.png
│   ├── pass_fail_chart.png
│   ├── attendance_analysis.png
│   └── grade_distribution.png
│
├── docs/
│   └── Project_Report.md
│
├── student_analysis.py
├── requirements.txt
├── README.md
├── .gitignore
└── Student_Performance_Dashboard_Starter.xlsx
```

## How to Run This Project

### Step 1: Clone the repository

```bash
git clone https://github.com/ishwarighorpade29-prog/Student-Performance-Analysis-Portfolio.git
```

### Step 2: Open the project folder

```bash
cd Student-Performance-Analysis-Portfolio
```

### Step 3: Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4: Run the Python program

```bash
python student_analysis.py
```

### Step 5: View the results

Open the `output` folder to view the generated charts, cleaned dataset and Excel report.

Open `Student_Performance_Dashboard_Starter.xlsx` to view the Excel dashboard.

## Key Findings

- The sample dataset contains 100 student records.
- Overall average marks are 63.48.
- Average student attendance is 81.78%.
- The calculated pass percentage is 90%.
- Subject-wise analysis helps identify differences in academic performance.

## Learning Outcomes

Through this project, I learned:

- Python programming for data analysis.
- Data cleaning using Pandas.
- Handling missing values.
- Exploratory Data Analysis (EDA).
- Data visualization using Matplotlib and Seaborn.
- Excel dashboard creation.
- Git and GitHub for project management.

## Future Enhancements

- Build an interactive dashboard using Power BI.
- Add SQL-based student performance analysis.
- Develop a machine learning model to predict student performance.
- Add more advanced performance indicators.

## Author

**Ishwari Ghorpade**

Aspiring Data Analyst | MCA Student

GitHub: [ishwarighorpade29-prog](https://github.com/ishwarighorpade29-prog)

---

*This project was developed as part of my Data Analyst Portfolio to demonstrate practical skills in data analysis and visualization.*
