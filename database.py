# ==========================================================
# CivicPulse AI - database.py
# Database Management Module
# ==========================================================

import sqlite3
from contextlib import closing
from werkzeug.security import generate_password_hash, check_password_hash

DATABASE = "civicpulse.db"


# ==========================================================
# Database Connection
# ==========================================================

def get_connection():
    """
    Create and return a SQLite connection.
    """
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# ==========================================================
# Create Database & Tables
# ==========================================================

def create_database():
    """
    Create all required tables if they do not exist.
    """

    with closing(get_connection()) as conn:
        cursor = conn.cursor()

        # -------------------------
        # Users Table
        # -------------------------
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """)

        # -------------------------
        # Chat History
        # -------------------------
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS chat_history(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT,
            question TEXT,
            answer TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """)

        # -------------------------
        # Crowd Reports
        # -------------------------
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS crowd_reports(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            image_name TEXT,
            crowd_level TEXT,
            risk_level TEXT,
            suggestion TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """)

        # -------------------------
        # Fake News Reports
        # -------------------------
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS fake_news_reports(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            news TEXT,
            verdict TEXT,
            confidence TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """)

        # -------------------------
        # Complaints
        # -------------------------
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS complaints(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT,
            complaint TEXT,
            category TEXT,
            priority TEXT,
            department TEXT,
            response_time TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """)

        conn.commit()


# ==========================================================
# Register User
# ==========================================================

def add_user(name, email, password):
    """
    Register a new user.
    """

    try:

        hashed_password = generate_password_hash(password)

        with closing(get_connection()) as conn:
            cursor = conn.cursor()

            cursor.execute("""
            INSERT INTO users(name,email,password)
            VALUES(?,?,?)
            """, (name, email, hashed_password))

            conn.commit()

        return True, "Registration Successful"

    except sqlite3.IntegrityError:
        return False, "Email already exists."

    except Exception:
        return False, "Unable to register user."


# ==========================================================
# Login Verification
# ==========================================================

def verify_user(email, password):
    """
    Verify login credentials.
    """

    with closing(get_connection()) as conn:

        cursor = conn.cursor()

        cursor.execute("""
        SELECT * FROM users
        WHERE email=?
        """, (email,))

        user = cursor.fetchone()

        if user and check_password_hash(user["password"], password):

            return {
                "id": user["id"],
                "name": user["name"],
                "email": user["email"]
            }

    return None


# ==========================================================
# User Profile
# ==========================================================

def get_user_profile(email):
    """
    Return profile information.
    """

    with closing(get_connection()) as conn:

        cursor = conn.cursor()

        cursor.execute("""
        SELECT id,name,email,created_at
        FROM users
        WHERE email=?
        """, (email,))

        user = cursor.fetchone()

        return dict(user) if user else None


# ==========================================================
# Save Chat History
# ==========================================================

def save_chat(email, question, answer):

    with closing(get_connection()) as conn:

        conn.execute("""
        INSERT INTO chat_history(email,question,answer)
        VALUES(?,?,?)
        """, (email, question, answer))

        conn.commit()


# ==========================================================
# Save Crowd Report
# ==========================================================

def save_crowd_report(image_name, crowd, risk, suggestion):

    with closing(get_connection()) as conn:

        conn.execute("""
        INSERT INTO crowd_reports
        (image_name,crowd_level,risk_level,suggestion)
        VALUES(?,?,?,?)
        """, (image_name, crowd, risk, suggestion))

        conn.commit()


# ==========================================================
# Save Fake News Report
# ==========================================================

def save_fake_news(news, verdict, confidence):

    with closing(get_connection()) as conn:

        conn.execute("""
        INSERT INTO fake_news_reports
        (news,verdict,confidence)
        VALUES(?,?,?)
        """, (news, verdict, confidence))

        conn.commit()


# ==========================================================
# Save Complaint
# ==========================================================

def save_complaint(email, complaint, category,
                   priority, department, response_time):

    with closing(get_connection()) as conn:

        conn.execute("""
        INSERT INTO complaints
        (email,complaint,category,priority,
        department,response_time)
        VALUES(?,?,?,?,?,?)
        """, (
            email,
            complaint,
            category,
            priority,
            department,
            response_time
        ))

        conn.commit()


# ==========================================================
# Dashboard Statistics
# ==========================================================

def get_dashboard_stats():

    with closing(get_connection()) as conn:

        cursor = conn.cursor()

        stats = {
            "users": cursor.execute(
                "SELECT COUNT(*) FROM users"
            ).fetchone()[0],

            "crowd_reports": cursor.execute(
                "SELECT COUNT(*) FROM crowd_reports"
            ).fetchone()[0],

            "fake_news_reports": cursor.execute(
                "SELECT COUNT(*) FROM fake_news_reports"
            ).fetchone()[0],

            "complaints": cursor.execute(
                "SELECT COUNT(*) FROM complaints"
            ).fetchone()[0]
        }

        return stats


# ==========================================================
# Recent Activity
# ==========================================================

def get_recent_activity(limit=5):

    with closing(get_connection()) as conn:

        cursor = conn.cursor()

        cursor.execute("""
        SELECT complaint AS activity,
               created_at
        FROM complaints
        ORDER BY id DESC
        LIMIT ?
        """, (limit,))

        return [dict(row) for row in cursor.fetchall()]