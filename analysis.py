import matplotlib.pyplot as plt
import pandas as pd

# Load data
df = pd.read_csv("data/students.csv")

print("\nDATASET SHAPE")
print(df.shape)

plt.figure(figsize=(8,5))

plt.scatter(
    df['study_hours'],
    df['cgpa']
)

plt.title("Study Hours vs CGPA")
plt.xlabel("Study Hours")
plt.ylabel("CGPA")

plt.savefig("outputs/study_hours_vs_cgpa.png")

plt.show()

print("FIRST 5 RECORDS")
print(df.head())

print("\nDATA INFORMATION")
print(df.info())

print("\nSUMMARY STATISTICS")
print(df.describe())

print("\nMISSING VALUES")
print(df.isnull().sum())

print("\nATTENDANCE VS CGPA CORRELATION")
print(df[['attendance', 'cgpa']].corr())

print("\nAVERAGE CGPA BY DEPARTMENT")

dept_cgpa = df.groupby('department')['cgpa'].mean()

print(dept_cgpa)


print("\nTOP 5 STUDENTS")

top_students = df.sort_values(by='cgpa', ascending=False)

print(top_students[['student_id', 'department', 'cgpa']].head())

plt.scatter(df['attendance'], df['cgpa'])

plt.title("Attendance vs CGPA")
plt.xlabel("Attendance")
plt.ylabel("CGPA")

plt.savefig("outputs/attendance_vs_cgpa.png")
plt.show()

plt.figure(figsize=(8,5))

dept_cgpa.plot(kind='bar')

plt.title("Average CGPA by Department")
plt.ylabel("CGPA")

plt.savefig("outputs/department_cgpa.png")
plt.show()

plt.figure(figsize=(8,5))

plt.hist(df['cgpa'], bins=5)

plt.title("CGPA Distribution")
plt.xlabel("CGPA")
plt.ylabel("Number of Students")

plt.savefig("outputs/cgpa_distribution.png")
plt.show()

print("\nSTUDY HOURS VS CGPA")

print(
    df[['study_hours', 'cgpa']].corr()
)

print("\nAVERAGE CGPA BY GENDER")

print(
    df.groupby('gender')['cgpa'].mean()
)

print("\nAVERAGE CGPA BY SCHOLARSHIP STATUS")

print(
    df.groupby('scholarship')['cgpa'].mean()
)

print("\nAVERAGE CGPA BY LEVEL")

print(
    df.groupby('level')['cgpa'].mean()
)