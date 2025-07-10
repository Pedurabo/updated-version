#!/usr/bin/env python3
"""
Waldorf University Database Connection Module
Handles all database operations and connections
"""

import os
import sqlite3
import psycopg2
from psycopg2.extras import DictCursor
from datetime import datetime
from contextlib import contextmanager
from typing import List, Dict, Optional, Any

# Database configuration
DB_CONFIG = {
    'sqlite': {
        'path': 'waldorf_university.db'
    },
    'postgresql': {
        'host': os.getenv('DB_HOST', 'localhost'),
        'port': os.getenv('DB_PORT', '5432'),
        'database': os.getenv('DB_NAME', 'waldorf_db'),
        'user': os.getenv('DB_USER', 'postgres'),
        'password': os.getenv('DB_PASSWORD', '')
    }
}

# Database mode (sqlite or postgresql)
DB_MODE = os.getenv('DB_MODE', 'sqlite')

@contextmanager
def get_db_connection():
    """Get database connection based on mode"""
    if DB_MODE == 'postgresql':
        conn = psycopg2.connect(
            host=DB_CONFIG['postgresql']['host'],
            port=DB_CONFIG['postgresql']['port'],
            database=DB_CONFIG['postgresql']['database'],
            user=DB_CONFIG['postgresql']['user'],
            password=DB_CONFIG['postgresql']['password'],
            cursor_factory=DictCursor
        )
    else:
        conn = sqlite3.connect(DB_CONFIG['sqlite']['path'])
        conn.row_factory = sqlite3.Row
    
    try:
        yield conn
        conn.commit()
    except Exception as e:
        conn.rollback()
        raise e
    finally:
        conn.close()

def migrate_to_postgresql():
    """Migrate data from SQLite to PostgreSQL"""
    # Get SQLite data
    with get_db_connection() as sqlite_conn:
        students = get_all_students()
        faculty = get_all_faculty()
        courses = get_all_courses()
    
    # Save to PostgreSQL
    DB_MODE = 'postgresql'
    with get_db_connection() as pg_conn:
        cur = pg_conn.cursor()
        
        # Create tables if they don't exist
        cur.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id VARCHAR(10) PRIMARY KEY,
                first_name VARCHAR(50),
                last_name VARCHAR(50),
                email VARCHAR(100) UNIQUE,
                major VARCHAR(50),
                academic_year INTEGER,
                gpa NUMERIC(3,2),
                phone VARCHAR(20),
                address TEXT,
                status VARCHAR(20),
                enrollment_date DATE
            )
        """)
        
        cur.execute("""
            CREATE TABLE IF NOT EXISTS faculty (
                id VARCHAR(10) PRIMARY KEY,
                first_name VARCHAR(50),
                last_name VARCHAR(50),
                department VARCHAR(50),
                title VARCHAR(50),
                email VARCHAR(100) UNIQUE,
                phone VARCHAR(20),
                office VARCHAR(20),
                specialization VARCHAR(100),
                hire_date DATE
            )
        """)
        
        cur.execute("""
            CREATE TABLE IF NOT EXISTS courses (
                id VARCHAR(10) PRIMARY KEY,
                course_name VARCHAR(100),
                department VARCHAR(50),
                credits INTEGER,
                instructor_id VARCHAR(10) REFERENCES faculty(id),
                capacity INTEGER,
                enrolled INTEGER DEFAULT 0,
                schedule VARCHAR(50),
                room VARCHAR(20),
                description TEXT
            )
        """)
        
        # Insert data
        for student in students:
            cur.execute("""
                INSERT INTO students (id, first_name, last_name, email, major, academic_year, gpa, 
                                    phone, address, status, enrollment_date)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (id) DO UPDATE SET
                    first_name = EXCLUDED.first_name,
                    last_name = EXCLUDED.last_name,
                    email = EXCLUDED.email,
                    major = EXCLUDED.major,
                    academic_year = EXCLUDED.academic_year,
                    gpa = EXCLUDED.gpa,
                    phone = EXCLUDED.phone,
                    address = EXCLUDED.address,
                    status = EXCLUDED.status,
                    enrollment_date = EXCLUDED.enrollment_date
            """, (
                student['id'],
                student['first_name'],
                student['last_name'],
                student['email'],
                student['major'],
                student['academic_year'],
                student['gpa'],
                student['phone'],
                student['address'],
                student['status'],
                student['enrollment_date']
            ))
        
        for f in faculty:
            cur.execute("""
                INSERT INTO faculty (id, first_name, last_name, department, title, email,
                                   phone, office, specialization, hire_date)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (id) DO UPDATE SET
                    first_name = EXCLUDED.first_name,
                    last_name = EXCLUDED.last_name,
                    department = EXCLUDED.department,
                    title = EXCLUDED.title,
                    email = EXCLUDED.email,
                    phone = EXCLUDED.phone,
                    office = EXCLUDED.office,
                    specialization = EXCLUDED.specialization,
                    hire_date = EXCLUDED.hire_date
            """, (
                f['id'],
                f['first_name'],
                f['last_name'],
                f['department'],
                f['title'],
                f['email'],
                f['phone'],
                f['office'],
                f['specialization'],
                f['hire_date']
            ))
        
        for course in courses:
            cur.execute("""
                INSERT INTO courses (id, course_name, department, credits, instructor_id,
                                   capacity, enrolled, schedule, room, description)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (id) DO UPDATE SET
                    course_name = EXCLUDED.course_name,
                    department = EXCLUDED.department,
                    credits = EXCLUDED.credits,
                    instructor_id = EXCLUDED.instructor_id,
                    capacity = EXCLUDED.capacity,
                    enrolled = EXCLUDED.enrolled,
                    schedule = EXCLUDED.schedule,
                    room = EXCLUDED.room,
                    description = EXCLUDED.description
            """, (
                course['id'],
                course['course_name'],
                course['department'],
                course['credits'],
                course['instructor_id'],
                course['capacity'],
                course['enrolled'],
                course['schedule'],
                course['room'],
                course['description']
            ))

def get_all_students():
    """Get all students from current database"""
    with get_db_connection() as conn:
        cur = conn.cursor()
        if DB_MODE == 'postgresql':
            cur.execute("SELECT * FROM students")
            return [dict(row) for row in cur.fetchall()]
        else:
            cur.execute("SELECT * FROM students")
            return [dict(row) for row in cur.fetchall()]

def get_all_faculty():
    """Get all faculty from current database"""
    with get_db_connection() as conn:
        cur = conn.cursor()
        if DB_MODE == 'postgresql':
            cur.execute("SELECT * FROM faculty")
            return [dict(row) for row in cur.fetchall()]
        else:
            cur.execute("SELECT * FROM faculty")
            return [dict(row) for row in cur.fetchall()]

def get_all_courses():
    """Get all courses from current database"""
    with get_db_connection() as conn:
        cur = conn.cursor()
        if DB_MODE == 'postgresql':
            cur.execute("SELECT * FROM courses")
            return [dict(row) for row in cur.fetchall()]
        else:
            cur.execute("SELECT * FROM courses")
            return [dict(row) for row in cur.fetchall()]

# Add more database operations here... 