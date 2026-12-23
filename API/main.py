
import sqlite3
from fastapi import FastAPI, HTTPException
from API.config import (
    DB_PATH,
    RISK_AVERAGE_THRESHOLD,
    RISK_DECLINE_THRESHOLD,
    RISK_ABSENCE_THRESHOLD
)


# Create database connection
def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


app = FastAPI()


# API 0: Get all subjects
@app.get("/subjects")
def get_subjects():
    conn = get_conn()

    try:
        subjects = conn.execute(
            "SELECT * FROM subjects ORDER BY id"
        ).fetchall()

        return [dict(row) for row in subjects]

    finally:
        conn.close()


# API 1: Get all classes
@app.get("/classes")
def get_classes():
    conn = get_conn()

    try:
        cursor = conn.execute("SELECT * FROM classes")
        classes = cursor.fetchall()
        return [dict(row) for row in classes]

    finally:
        conn.close()


# API 2: Get class summary
@app.get("/classes/{class_id}/summary")
def get_class_summary(class_id: int):
    conn = get_conn()

    try:
        # Check whether the class exists
        class_exists = conn.execute(
            "SELECT id FROM classes WHERE id = ?",
            (class_id,)
        ).fetchone()

        if class_exists is None:
            raise HTTPException(
                status_code=404,
                detail="Class not found"
            )

        summary = conn.execute("""
            SELECT
                COUNT(DISTINCT students.id) AS student_count,
                COUNT(DISTINCT assessments.id) AS assessment_count,
                AVG(
                    CASE
                        WHEN scores.marks_obtained IS NOT NULL
                        THEN scores.marks_obtained * 100.0
                             / assessments.max_marks
                    END
                ) AS class_average,
                AVG(
                    CASE
                        WHEN scores.marks_obtained IS NOT NULL
                             AND scores.marks_obtained * 100.0
                                 / assessments.max_marks >= 40
                        THEN 1.0
                        WHEN scores.marks_obtained IS NOT NULL
                        THEN 0.0
                    END
                ) * 100 AS pass_rate,
                AVG(
                    CASE
                        WHEN scores.marks_obtained IS NOT NULL THEN 1.0
                        ELSE 0.0
                    END
                ) * 100 AS attendance_rate

            FROM students
            LEFT JOIN assessments
                ON assessments.class_id = students.class_id
            LEFT JOIN scores
                ON scores.student_id = students.id
                AND scores.assessment_id = assessments.id

            WHERE students.class_id = ?
        """, (class_id,)).fetchone()

        return {
            "class_id": class_id,
            "student_count": summary["student_count"],
            "assessment_count": summary["assessment_count"],
            "class_average_percentage": round(summary["class_average"] or 0, 2),
            "pass_rate_percentage": round(summary["pass_rate"] or 0, 2),
            "attendance_rate_percentage": round(summary["attendance_rate"] or 0, 2)
        }

    finally:
        conn.close()


# API 3: Get class performance trend
@app.get("/classes/{class_id}/trend")
def get_class_trend(class_id: int):
    conn = get_conn()

    try:
        # Check whether the class exists
        class_exists = conn.execute(
            "SELECT id FROM classes WHERE id = ?",
            (class_id,)
        ).fetchone()

        if class_exists is None:
            raise HTTPException(
                status_code=404,
                detail="Class not found"
            )

        trend = conn.execute("""
            SELECT
                assessments.id AS assessment_id,
                assessments.title,
                assessments.held_on,
                ROUND(
                    AVG(
                        scores.marks_obtained * 100.0
                        / assessments.max_marks
                    ),
                    2
                ) AS class_average_percentage

            FROM assessments

            LEFT JOIN students
                ON students.class_id = assessments.class_id

            LEFT JOIN scores
                ON scores.assessment_id = assessments.id
                AND scores.student_id = students.id

            WHERE assessments.class_id = ?

            GROUP BY
                assessments.id,
                assessments.title,
                assessments.held_on

            ORDER BY
                assessments.held_on ASC,
                assessments.id ASC

        """, (class_id,)).fetchall()

        return [dict(row) for row in trend]

    finally:
        conn.close()


# API 4: Get topic-wise class performance

@app.get("/classes/{class_id}/topics")
def get_class_topics(class_id: int, subject_id: int | None = None):
    conn = get_conn()

    try:
        # Check whether the class exists
        class_exists = conn.execute(
            "SELECT id FROM classes WHERE id = ?",
            (class_id,)
        ).fetchone()

        if class_exists is None:
            raise HTTPException(
                status_code=404,
                detail="Class not found"
            )

        query = """
            SELECT
                topics.id AS topic_id,
                topics.name AS topic_name,
                subjects.id AS subject_id,
                subjects.name AS subject_name,

                ROUND(
                    AVG(
                        scores.marks_obtained * 100.0
                        / assessments.max_marks
                    ),
                    2
                ) AS average_percentage

            FROM topics

            JOIN subjects
                ON subjects.id = topics.subject_id

            JOIN assessments
                ON assessments.topic_id = topics.id
                AND assessments.class_id = ?

            JOIN students
                ON students.class_id = assessments.class_id

            LEFT JOIN scores
                ON scores.assessment_id = assessments.id
                AND scores.student_id = students.id

            WHERE (? IS NULL OR subjects.id = ?)

            GROUP BY
                topics.id,
                topics.name,
                subjects.id,
                subjects.name

            ORDER BY average_percentage ASC
        """

        topics = conn.execute(
            query,
            (class_id, subject_id, subject_id)
        ).fetchall()

        return [dict(row) for row in topics]

    finally:
        conn.close()


# API 5: Get class score distribution

@app.get("/classes/{class_id}/distribution")
def get_class_distribution(class_id: int):
    conn = get_conn()

    try:
        # Check whether the class exists
        class_exists = conn.execute(
            "SELECT id FROM classes WHERE id = ?",
            (class_id,)
        ).fetchone()

        if class_exists is None:
            raise HTTPException(
                status_code=404,
                detail="Class not found"
            )

        distribution = conn.execute("""
            SELECT
                CASE
                    WHEN average_percentage < 40 THEN "0-39%"
                    WHEN average_percentage < 60 THEN "40-59%"
                    WHEN average_percentage < 80 THEN "60-79%"
                    ELSE "80-100%"
                END AS score_range,

                COUNT(*) AS student_count

            FROM (
                SELECT
                    students.id AS student_id,

                    AVG(
                        scores.marks_obtained * 100.0
                        / assessments.max_marks
                    ) AS average_percentage

                FROM students

                LEFT JOIN assessments
                    ON assessments.class_id = students.class_id

                LEFT JOIN scores
                    ON scores.student_id = students.id
                    AND scores.assessment_id = assessments.id

                WHERE students.class_id = ?

                GROUP BY students.id
            )

            WHERE average_percentage IS NOT NULL

            GROUP BY score_range

            ORDER BY
                CASE score_range
                    WHEN "0-39%" THEN 1
                    WHEN "40-59%" THEN 2
                    WHEN "60-79%" THEN 3
                    WHEN "80-100%" THEN 4
                END

        """, (class_id,)).fetchall()

        return [dict(row) for row in distribution]

    finally:
        conn.close()


# API 6: Get at-risk students

@app.get("/classes/{class_id}/at-risk")
def get_at_risk_students(class_id: int):
    conn = get_conn()

    try:
        # Check whether the class exists
        class_exists = conn.execute(
            "SELECT id FROM classes WHERE id = ?",
            (class_id,)
        ).fetchone()

        if class_exists is None:
            raise HTTPException(
                status_code=404,
                detail="Class not found"
            )

        students = conn.execute("""
            SELECT
                students.id AS student_id,
                students.roll_no,
                students.full_name,

                AVG(
                    scores.marks_obtained * 100.0
                    / assessments.max_marks
                ) AS overall_average,

                SUM(
                    CASE
                        WHEN scores.marks_obtained IS NULL THEN 1
                        ELSE 0
                    END
                ) AS absence_count

            FROM students

            LEFT JOIN assessments
                ON assessments.class_id = students.class_id

            LEFT JOIN scores
                ON scores.student_id = students.id
                AND scores.assessment_id = assessments.id

            WHERE students.class_id = ?

            GROUP BY
                students.id,
                students.roll_no,
                students.full_name

        """, (class_id,)).fetchall()

        at_risk_students = []

        for student in students:
            reasons = []

            overall_average = student["overall_average"] or 0
            absence_count = student["absence_count"] or 0

            # Rule 1: Overall average below 40%
            if overall_average < RISK_AVERAGE_THRESHOLD:
                reasons.append("Overall average is below 40%")

            # Rule 2: Absent for 2 or more assessments
            if absence_count >= RISK_ABSENCE_THRESHOLD:
                reasons.append(
                    f"Missed {absence_count} assessments"
                )

            # Rule 3: Recent performance has declined
            scores = conn.execute("""
                SELECT
                    scores.marks_obtained * 100.0
                    / assessments.max_marks AS percentage

                FROM assessments

                JOIN scores
                    ON scores.assessment_id = assessments.id

                WHERE assessments.class_id = ?
                    AND scores.student_id = ?
                    AND scores.marks_obtained IS NOT NULL

                ORDER BY
                    assessments.held_on DESC,
                    assessments.id DESC

            """, (class_id, student["student_id"])).fetchall()

            percentages = [row["percentage"] for row in scores]

            if len(percentages) > 3:
                recent_average = sum(percentages[:3]) / 3
                earlier_average = sum(percentages[3:]) / len(percentages[3:])

                if earlier_average - recent_average >= RISK_DECLINE_THRESHOLD:
                    reasons.append(
                        "Recent performance has dropped by 15 or more percentage points"
                    )

            if reasons:
                at_risk_students.append({
                    "student_id": student["student_id"],
                    "roll_no": student["roll_no"],
                    "full_name": student["full_name"],
                    "overall_average_percentage": round(overall_average, 2),
                    "absence_count": absence_count,
                    "reasons": reasons
                })

        return at_risk_students

    finally:
        conn.close()

from fastapi.staticfiles import StaticFiles
# Must come AFTER all API routes, or it will hide them
app.mount("/", StaticFiles(directory="static", html=True), name="static")
