-- Enable foreign key checking
PRAGMA foreign_keys = ON;

-- 1. CLASSES TABLE
CREATE TABLE IF NOT EXISTS classes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(50) NOT NULL,
    teacher_name VARCHAR(50) NOT NULL
);

-- 2. STUDENTS TABLE
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    roll_no VARCHAR(20) NOT NULL,
    full_name VARCHAR(50) NOT NULL,
    class_id INTEGER NOT NULL,

    FOREIGN KEY (class_id)
        REFERENCES classes(id),

    UNIQUE (class_id, roll_no)
);

-- 3. SUBJECTS TABLE
CREATE TABLE IF NOT EXISTS subjects (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(50) NOT NULL UNIQUE
);

-- 4. TOPICS TABLE
CREATE TABLE IF NOT EXISTS topics (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    subject_id INTEGER NOT NULL,
    name VARCHAR(50) NOT NULL,

    FOREIGN KEY (subject_id)
        REFERENCES subjects(id),

    UNIQUE (subject_id, name)
);

-- 5. ASSESSMENTS TABLE
CREATE TABLE IF NOT EXISTS assessments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    class_id INTEGER NOT NULL,
    subject_id INTEGER NOT NULL,
    topic_id INTEGER NOT NULL,
    title VARCHAR(50) NOT NULL,
    type VARCHAR(20) NOT NULL
        CHECK (type IN ('quiz', 'unit test', 'exam')),
    held_on DATE NOT NULL,
    max_marks REAL NOT NULL
        CHECK (max_marks > 0),

    FOREIGN KEY (class_id)
        REFERENCES classes(id),

    FOREIGN KEY (subject_id)
        REFERENCES subjects(id),

    FOREIGN KEY (topic_id)
        REFERENCES topics(id)
);

-- 6. SCORES TABLE
CREATE TABLE IF NOT EXISTS scores (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER NOT NULL,
    assessment_id INTEGER NOT NULL,
    marks_obtained REAL DEFAULT NULL,

    FOREIGN KEY (student_id)
        REFERENCES students(id),

    FOREIGN KEY (assessment_id)
        REFERENCES assessments(id),

    UNIQUE (student_id, assessment_id),

    CHECK (
        marks_obtained IS NULL
        OR marks_obtained >= 0
    )
);

-- Ensure marks do not exceed assessment maximum
CREATE TRIGGER IF NOT EXISTS check_score_insert
BEFORE INSERT ON scores
WHEN NEW.marks_obtained IS NOT NULL
BEGIN
    SELECT CASE
        WHEN NEW.marks_obtained >
            (SELECT max_marks
             FROM assessments
             WHERE id = NEW.assessment_id)
        THEN RAISE(ABORT, 'Marks cannot exceed maximum marks')
    END;
END;

CREATE TRIGGER IF NOT EXISTS check_score_update
BEFORE UPDATE OF marks_obtained, assessment_id ON scores
WHEN NEW.marks_obtained IS NOT NULL
BEGIN
    SELECT CASE
        WHEN NEW.marks_obtained >
            (SELECT max_marks
             FROM assessments
             WHERE id = NEW.assessment_id)
        THEN RAISE(ABORT, 'Marks cannot exceed maximum marks')
    END;
END;