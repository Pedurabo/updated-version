#!/usr/bin/env python3
"""
Waldorf University Database Initialization Script
This script drops all existing data and creates a fresh database with sample data
"""

import sqlite3
import os

def init_database():
    """Initialize the SQLite database with the schema"""
    db_path = 'waldorf_university.db'
    
    # Remove existing database if it exists
    if os.path.exists(db_path):
        os.remove(db_path)
    
    # Create new database and apply schema
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    try:
        # Read and execute schema file
        with open('fresh_database_schema.sql', 'r') as f:
            schema = f.read()
            cursor.executescript(schema)
        
        # Insert some sample data
        cursor.executescript("""
            -- Sample Students
            INSERT INTO students (id, first_name, last_name, email, major, academic_year, status)
            VALUES 
                ('S001', 'John', 'Doe', 'john.doe@waldorf.edu', 'Computer Science', 3, 'active'),
                ('S002', 'Jane', 'Smith', 'jane.smith@waldorf.edu', 'Biology', 2, 'active'),
                ('S003', 'Bob', 'Johnson', 'bob.johnson@waldorf.edu', 'Mathematics', 4, 'active');

            -- Sample Faculty
            INSERT INTO faculty (id, first_name, last_name, email, department, title)
            VALUES 
                ('F001', 'Dr. Alice', 'Brown', 'alice.brown@waldorf.edu', 'Computer Science', 'Professor'),
                ('F002', 'Dr. James', 'Wilson', 'james.wilson@waldorf.edu', 'Biology', 'Associate Professor'),
                ('F003', 'Dr. Sarah', 'Davis', 'sarah.davis@waldorf.edu', 'Mathematics', 'Assistant Professor');

            -- Sample Courses
            INSERT INTO courses (id, course_name, course_code, department, credits, instructor_id)
            VALUES 
                ('C001', 'Introduction to Programming', 'CS101', 'Computer Science', 3, 'F001'),
                ('C002', 'Cell Biology', 'BIO201', 'Biology', 4, 'F002'),
                ('C003', 'Calculus I', 'MATH101', 'Mathematics', 4, 'F003');
        """)
        
        conn.commit()
        print("Database initialized successfully!")
        
    except Exception as e:
        print(f"Error initializing database: {str(e)}")
        conn.rollback()
    finally:
        conn.close()

if __name__ == '__main__':
    init_database() 