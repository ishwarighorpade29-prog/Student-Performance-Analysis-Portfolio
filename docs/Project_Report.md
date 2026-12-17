# Project Report: Student Performance Analysis

## 1. Introduction
This project demonstrates a basic analytics workflow using student assessment data. It examines marks in Mathematics, Science and English, alongside attendance and weekly study hours.

## 2. Problem Statement
Educational institutions need a clear way to summarize academic performance, identify students who may need support, and compare outcomes across subjects. Raw spreadsheet records can make these patterns difficult to see.

## 3. Objectives
- Inspect and clean student records.
- Calculate total marks, average marks, grades and pass/fail status.
- Compare subject-level performance.
- Explore attendance and study-hour patterns.
- Present findings in an Excel report and charts.

## 4. Dataset Description
The practice dataset contains 100 synthetic records with student ID, gender, class, three subject marks, attendance percentage and study hours. A small number of missing values are intentionally included so the cleaning process can be demonstrated.

## 5. Methodology
1. Load the CSV file using Pandas.
2. Inspect record counts, data types and missing values.
3. Remove duplicate rows.
4. Fill missing numeric values with the median of the respective column.
5. Calculate total and average marks.
6. Mark a student as Pass only when all three subject marks are at least 35.
7. Assign a grade based on average marks.
8. Summarize results and create charts.
9. Export the cleaned data and summaries to CSV and Excel.

## 6. Tools and Technologies
Python, Pandas, NumPy, Matplotlib, Seaborn, OpenPyXL and Microsoft Excel.

## 7. Expected Outputs
A cleaned dataset, multi-sheet Excel workbook, subject comparison chart, pass/fail chart, attendance scatter plot and grade distribution chart.

## 8. Interpretation Guidelines
Compare subject averages to identify relative strengths and improvement areas. Review students with low averages for possible academic support. Attendance and marks can be compared visually, but a scatter plot alone cannot prove that attendance causes higher marks.

## 9. Limitations
The dataset is synthetic, small and designed for learning. It does not include factors such as prior achievement, teaching methods, family circumstances or assessment difficulty. The findings should not be used to make real decisions about students.

## 10. Conclusion
This project shows how Python can turn a simple CSV dataset into useful summaries, visualizations and an Excel report. It demonstrates core data analyst skills: data inspection, cleaning, feature creation, aggregation, visualization and communication.
