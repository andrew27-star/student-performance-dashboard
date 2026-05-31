import pandas as pd
import random

departments = [
    "Computer Science",
    "Mathematics",
    "Physics",
    "Statistics",
    "Engineering"
]

genders = ["Male", "Female"]

data = []

for student_id in range(1, 1001):

    gender = random.choice(genders)

    age = random.randint(16, 30)

    department = random.choice(departments)

    level = random.choice([100, 200, 300, 400, 500])

    attendance = random.randint(50, 100)

    study_hours = random.randint(5, 40)

    scholarship = random.choice(["Yes", "No"])

    test_score = random.randint(40, 100)

    assignment_score = random.randint(40, 100)

    cgpa = (
        attendance * 0.015
        + study_hours * 0.05
        + test_score * 0.015
        + assignment_score * 0.01
    ) / 1.2

    if scholarship == "Yes":
        cgpa += 0.2

    cgpa = round(min(max(cgpa, 1.0), 5.0), 2)

    data.append([
        student_id,
        gender,
        age,
        department,
        level,
        attendance,
        study_hours,
        scholarship,
        test_score,
        assignment_score,
        cgpa
    ])

df = pd.DataFrame(
    data,
    columns=[
        "student_id",
        "gender",
        "age",
        "department",
        "level",
        "attendance",
        "study_hours",
        "scholarship",
        "test_score",
        "assignment_score",
        "cgpa"
    ]
)

df.to_csv("data/students.csv", index=False)

print("1000 enhanced student records generated!")