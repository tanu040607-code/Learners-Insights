import sqlite3
import random
from pathlib import Path
from datetime import date, timedelta

# Database location
BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "learner_insights.db"

random.seed(42)

conn = sqlite3.connect(DB_PATH)
conn.execute("PRAGMA foreign_keys = ON")
cursor = conn.cursor()

try:
    # Clear old data
    cursor.execute("DELETE FROM scores")
    cursor.execute("DELETE FROM assessments")
    cursor.execute("DELETE FROM topics")
    cursor.execute("DELETE FROM subjects")
    cursor.execute("DELETE FROM students")
    cursor.execute("DELETE FROM classes")
    cursor.execute("DELETE FROM sqlite_sequence")

    # 1. Insert classes
    classes = [
        ("Grade 8-A", "Mr. Kumar"),
        ("Grade 8-B", "Ms. Priya"),
        ("Grade 8-C", "Mr. Ravi")
    ]
    cursor.executemany(
        "INSERT INTO classes (name, teacher_name) VALUES (?, ?)",
        classes
    )

    # 2. Insert students
    students = []
    for class_id in range(1, 4):
        for i in range(1, 41):
            roll_no = f"8{class_id}-{i:03d}"
            full_name = f"Student {class_id}-{i}"
            students.append((roll_no, full_name, class_id))

    cursor.executemany(
        "INSERT INTO students (roll_no, full_name, class_id) VALUES (?, ?, ?)",
        students
    )

    # 3. Insert subjects
    subjects = ["Mathematics", "Science", "English"]
    cursor.executemany(
        "INSERT INTO subjects (name) VALUES (?)",
        [(subject,) for subject in subjects]
    )

    # 4. Insert topics
    topic_names = {
        "Mathematics": ["Algebra", "Geometry", "Fractions", "Statistics", "Numbers"],
        "Science": ["Physics", "Chemistry", "Biology", "Light", "Energy"],
        "English": ["Grammar", "Writing", "Reading", "Vocabulary", "Literature"]
    }

    for subject_id, subject in enumerate(subjects, start=1):
        for topic in topic_names[subject]:
            cursor.execute(
                "INSERT INTO topics (subject_id, name) VALUES (?, ?)",
                (subject_id, topic)
            )

    # 5. Insert assessments
    assessment_ids = []
    today = date.today()

    for class_id in range(1, 4):
        for i in range(1, 9):
            subject_id = ((i - 1) % 3) + 1
            topic_id = ((subject_id - 1) * 5) + ((i - 1) % 5) + 1
            assessment_type = ["quiz", "unit test", "exam"][(i - 1) % 3]
            held_on = today - timedelta(days=(8 - i) * 7)
            title = f"Assessment {i}"
            max_marks = 100

            cursor.execute(
                """INSERT INTO assessments
                (class_id, subject_id, topic_id, title, type, held_on, max_marks)
                VALUES (?, ?, ?, ?, ?, ?, ?)""",
                (class_id, subject_id, topic_id, title,
                 assessment_type, held_on.isoformat(), max_marks)
            )
            assessment_ids.append((class_id, cursor.lastrowid))

    # 6. Insert scores
    for student_id in range(1, 121):
        class_id = ((student_id - 1) // 40) + 1

        for assessment_class_id, assessment_id in assessment_ids:
            if assessment_class_id == class_id:
                marks = None if random.random() < 0.05 else random.randint(30, 95)

                cursor.execute(
                    """INSERT INTO scores
                    (student_id, assessment_id, marks_obtained)
                    VALUES (?, ?, ?)""",
                    (student_id, assessment_id, marks)
                )

    conn.commit()

    # 7. Display record counts
    print("Database seeding completed successfully!")

    for table in ["classes", "students", "subjects",
                  "topics", "assessments", "scores"]:
        cursor.execute(f"SELECT COUNT(*) FROM {table}")
        print(f"{table}: {cursor.fetchone()[0]} records")

except Exception as e:
    conn.rollback()
    print("Error:", e)

finally:
    conn.close()