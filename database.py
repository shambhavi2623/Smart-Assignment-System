import sqlite3
import os

# ---------------- DATABASE PATH ---------------- #

DB_FOLDER = "database"
DB_PATH = os.path.join(DB_FOLDER, "smart_assignment.db")

# Create database folder if not exists
os.makedirs(DB_FOLDER, exist_ok=True)


# ---------------- CONNECT DATABASE ---------------- #

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()


# ---------------- CREATE TABLES ---------------- #

def create_tables():

    # ---------- STUDENTS TABLE ---------- #

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        roll_no TEXT PRIMARY KEY,
        name TEXT NOT NULL,
        dob TEXT NOT NULL,
        course TEXT NOT NULL,
        batch TEXT NOT NULL,
        section TEXT NOT NULL
    )
    """)

    # ---------- ASSIGNMENTS TABLE ---------- #

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS assignments (
        assignment_id INTEGER PRIMARY KEY AUTOINCREMENT,
        teacher_name TEXT NOT NULL,
        subject TEXT NOT NULL,
        assignment_name TEXT NOT NULL,
        deadline TEXT NOT NULL,
        total_marks INTEGER NOT NULL,
        course TEXT NOT NULL,
        batch TEXT NOT NULL,
        section TEXT NOT NULL
    )
    """)

    # ---------- SUBMISSIONS TABLE ---------- #

    cursor.execute("""
CREATE TABLE IF NOT EXISTS submissions (
    submission_id INTEGER PRIMARY KEY AUTOINCREMENT,
    assignment_id INTEGER NOT NULL,
    roll_no TEXT NOT NULL,
    pdf_path TEXT NOT NULL,
    submitted_at TEXT NOT NULL,
    marks INTEGER DEFAULT 0,
    suspicion TEXT DEFAULT 'Safe',
    reason TEXT DEFAULT '',
    similarity_percentage REAL DEFAULT 0.0,
    FOREIGN KEY (assignment_id) REFERENCES assignments (assignment_id),
    FOREIGN KEY (roll_no) REFERENCES students (roll_no)
)
""")


# ---------------- INSERT SAMPLE STUDENTS ---------------- #

def insert_sample_students():

    sample_students = [

        ("24BCON1329", "Shambhavi Singh", "26/07/2006", "BTech CSE Core", "2024-2028", "I"),
        ("24BCON1335", "Arjun Kumar", "14/12/2004", "BTech CSE Core", "2024-2028", "I"),
        ("24BCON1285", "Akansha Lamba", "11/08/2005", "BTech CSE Core", "2024-2028", "I"),
        ("24BCON2938", "Prince Soni", "23/09/2006", "BTech CSE Core", "2024-2028", "I"),
        ("24BCON1356", "Manjari Aggarwal", "13/02/2006", "BTech CSE Core", "2024-2028", "I"),

    ]

    cursor.executemany("""
    INSERT OR IGNORE INTO students
    VALUES (?, ?, ?, ?, ?, ?)
    """, sample_students)

    conn.commit()


# ---------------- STUDENT LOGIN ---------------- #

def verify_student_login(roll_no, dob):

    cursor.execute("""
    SELECT * FROM students
    WHERE roll_no = ? AND dob = ?
    """, (roll_no, dob))

    return cursor.fetchone()


# ---------------- GET STUDENT INFO ---------------- #

def get_student_details(roll_no):

    cursor.execute("""
    SELECT * FROM students
    WHERE roll_no = ?
    """, (roll_no,))

    return cursor.fetchone()


# ---------------- CREATE DATABASE ---------------- #

create_tables()
insert_sample_students()

# ---------------- ADD ASSIGNMENT ---------------- #

def add_assignment(
                   teacher_name,
                   subject,
                   assignment_name,
                   deadline,
                   total_marks,
                   course,
                   batch,
                   section
                   ):

    cursor.execute("""
    INSERT INTO assignments
    (
        teacher_name,
        subject,
        assignment_name,
        deadline,
        total_marks,
        course,
        batch,
        section
    )
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """,
    (
        teacher_name,   
        subject,
        assignment_name,
        deadline,
        total_marks,
        course,
        batch,
        section
    ))

    conn.commit()

    # ---------------- GET ASSIGNMENTS ---------------- #

def get_assignments(course, batch, section):

    cursor.execute("""
    SELECT * FROM assignments
    WHERE course = ? AND batch = ? AND section = ?
    """, (course, batch, section))

    return cursor.fetchall()

def get_courses_batches_sections():

    conn = sqlite3.connect("database/smart_assignment.db")

    cursor = conn.cursor()

    cursor.execute("""
        SELECT DISTINCT course, batch, section
        FROM students
    """)

    data = cursor.fetchall()

    conn.close()

    return data
def get_teacher_assignments(
    teacher_name,
    course,
    batch,
    section
):

    cursor.execute("""
    SELECT * FROM assignments
    WHERE
    teacher_name = ?
    AND course = ?
    AND batch = ?
    AND section = ?
    """,
    (
        teacher_name,
        course,
        batch,
        section
    ))

    return cursor.fetchall()

def submit_assignment(
        assignment_id,
        student_id,
        pdf_path,
        submitted_at,
        suspicion,
        reason,
        similarity_percentage
    ):

    cursor.execute("""
    INSERT INTO submissions
    (
        assignment_id,
        roll_no,
        pdf_path,
        submitted_at,
        suspicion,
        reason,
        similarity_percentage
    )
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """,
    (
        assignment_id,
        student_id,
        pdf_path,
        submitted_at,
        suspicion,
        reason,
        similarity_percentage
    ))

    conn.commit()
    
def get_student_submissions(roll_no):

     cursor.execute("""
     SELECT * FROM submissions
     WHERE roll_no = ?
     """, (roll_no,))

     return cursor.fetchall()
 
def delete_submission(submission_id):

    cursor.execute("""
    DELETE FROM submissions
    WHERE submission_id = ?
    """, (submission_id,))

    conn.commit()
    
def get_subject_submissions(subject):

    cursor.execute("""
    SELECT
        students.name,
        students.roll_no,
        submissions.pdf_path,
        submissions.submitted_at,
        submissions.marks,
        assignments.assignment_name,
        submissions.suspicion,
        submissions.reason,
        submissions.similarity_percentage,
        submissions.submission_id
        
    FROM submissions

    JOIN students
    ON submissions.roll_no = students.roll_no

    JOIN assignments
    ON submissions.assignment_id = assignments.assignment_id

    WHERE assignments.subject = ?
    """, (subject,))

    return cursor.fetchall()
def delete_assignment(assignment_id):

    cursor.execute("""
    DELETE FROM assignments
    WHERE assignment_id = ?
    """, (assignment_id,))

    conn.commit()
    
def update_assignment(
    assignment_id,
    subject,
    assignment_name,
    deadline,
    total_marks
):

    cursor.execute("""
    UPDATE assignments

    SET
        subject = ?,
        assignment_name = ?,
        deadline = ?,
        total_marks = ?

    WHERE assignment_id = ?
    """, (
        subject,
        assignment_name,
        deadline,
        total_marks,
        assignment_id
    ))

    conn.commit()
    
def update_marks(submission_id, marks):

    cursor.execute("""
    UPDATE submissions
    SET marks = ?
    WHERE submission_id = ?
    """, (marks, submission_id))

    conn.commit()