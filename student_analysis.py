from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

BASE = Path(__file__).resolve().parent
DATA = BASE / "dataset" / "student_data.csv"
OUT = BASE / "output"
OUT.mkdir(exist_ok=True)

df = pd.read_csv(DATA)
print("Raw records:", len(df))
print("\nMissing values before cleaning:\n", df.isna().sum())
df = df.drop_duplicates()
for col in ["Math", "Science", "English", "Attendance", "Study_Hours"]:
    df[col] = df[col].fillna(df[col].median())

subjects = ["Math", "Science", "English"]
df["Total_Marks"] = df[subjects].sum(axis=1)
df["Average_Marks"] = df[subjects].mean(axis=1).round(2)
df["Result"] = np.where((df[subjects] >= 35).all(axis=1), "Pass", "Fail")

def grade(x):
    if x >= 90: return "A+"
    if x >= 80: return "A"
    if x >= 70: return "B"
    if x >= 60: return "C"
    if x >= 50: return "D"
    return "F"

df["Grade"] = df["Average_Marks"].apply(grade)
df["Performance_Band"] = pd.cut(
    df["Average_Marks"], bins=[-1, 49.99, 59.99, 69.99, 79.99, 89.99, 100],
    labels=["Below 50", "50-59", "60-69", "70-79", "80-89", "90-100"]
)

subject_summary = df[subjects].agg(["mean", "min", "max"]).round(2)
class_summary = df.groupby("Class").agg(
    Students=("Student_ID", "count"),
    Average_Marks=("Average_Marks", "mean"),
    Average_Attendance=("Attendance", "mean")
).round(2)
grade_summary = df["Grade"].value_counts().sort_index().rename_axis("Grade").reset_index(name="Students")
result_summary = df["Result"].value_counts().rename_axis("Result").reset_index(name="Students")

# Save cleaned data and analysis tables
df.to_csv(OUT / "cleaned_student_data.csv", index=False)
with pd.ExcelWriter(OUT / "Student_Performance_Professional_Report.xlsx", engine="openpyxl") as writer:
    df.to_excel(writer, sheet_name="Student_Data", index=False)
    subject_summary.to_excel(writer, sheet_name="Subject_Summary")
    class_summary.to_excel(writer, sheet_name="Class_Summary")
    grade_summary.to_excel(writer, sheet_name="Grade_Summary", index=False)
    result_summary.to_excel(writer, sheet_name="Result_Summary", index=False)

# Charts
sns.set_theme(style="whitegrid")
plt.figure(figsize=(8,5))
sns.barplot(x=subjects, y=[df[s].mean() for s in subjects])
plt.title("Average Marks by Subject")
plt.ylabel("Average Marks")
plt.ylim(0,100)
plt.tight_layout()
plt.savefig(OUT/"subject_performance.png", dpi=160)
plt.close()

plt.figure(figsize=(6,6))
df["Result"].value_counts().plot.pie(autopct="%1.1f%%", startangle=90)
plt.title("Pass and Fail Distribution")
plt.ylabel("")
plt.tight_layout()
plt.savefig(OUT/"pass_fail_chart.png", dpi=160)
plt.close()

plt.figure(figsize=(8,5))
sns.scatterplot(data=df, x="Attendance", y="Average_Marks", hue="Result", s=65)
plt.title("Attendance vs Average Marks")
plt.tight_layout()
plt.savefig(OUT/"attendance_analysis.png", dpi=160)
plt.close()

plt.figure(figsize=(8,5))
sns.countplot(data=df, x="Grade", order=["A+","A","B","C","D","F"])
plt.title("Student Grade Distribution")
plt.tight_layout()
plt.savefig(OUT/"grade_distribution.png", dpi=160)
plt.close()

print("\n===== KEY PERFORMANCE INDICATORS =====")
print("Students:", len(df))
print("Average marks:", round(df["Average_Marks"].mean(), 2))
print("Pass percentage:", round((df["Result"] == "Pass").mean()*100, 2), "%")
print("Average attendance:", round(df["Attendance"].mean(), 2), "%")
print("\nSubject averages:\n", df[subjects].mean().round(2))
print("\nGrade distribution:\n", df["Grade"].value_counts())
print("\nDone! Check the output folder for CSV, Excel report and PNG charts.")
