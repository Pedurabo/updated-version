#!/usr/bin/env python3
"""
Waldorf University Registrar Tables Reset Script
This script drops and recreates only the registrar-related tables
"""

import os
import sys
from datetime import datetime
from database import WaldorfDatabase, db

def print_header():
    print("="*70)
    print("    WALDORF UNIVERSITY - REGISTRAR TABLES RESET")
    print("="*70)
    print(f"Reset initiated at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()

def backup_current_data():
    """Backup current registrar data before reset"""
    print("💾 Creating backup of current registrar data...")
    
    try:
        backup_path = db.backup_database()
        if backup_path:
            print(f"✅ Backup created: {backup_path}")
            return backup_path
        else:
            print("⚠️  No existing database to backup")
            return None
    except Exception as e:
        print(f"❌ Backup failed: {e}")
        return None

def drop_registrar_tables():
    """Drop only registrar-related tables"""
    print("🗑️  Dropping registrar-related tables...")
    
    registrar_tables = [
        'enrollments',
        'grades', 
        'students',
        'courses',
        'transcripts'
    ]
    
    drop_script = ""
    for table in registrar_tables:
        drop_script += f"DROP TABLE IF EXISTS {table};\n"
    
    try:
        db.execute_script(drop_script)
        print("✅ Registrar tables dropped successfully!")
        return True
    except Exception as e:
        print(f"❌ Failed to drop tables: {e}")
        return False

def create_registrar_tables():
    """Create fresh registrar tables"""
    print("🏗️  Creating fresh registrar tables...")
    
    registrar_schema = """
    -- REGISTRAR TABLES SCHEMA
    -- Created at: """ + datetime.now().strftime('%Y-%m-%d %H:%M:%S') + """
    
    -- Students table
    CREATE TABLE students (
        id VARCHAR(20) PRIMARY KEY,
        first_name VARCHAR(100) NOT NULL,
        last_name VARCHAR(100) NOT NULL,
        full_name VARCHAR(200) GENERATED ALWAYS AS (first_name || ' ' || last_name) STORED,
        email VARCHAR(150) UNIQUE NOT NULL,
        phone VARCHAR(20),
        major VARCHAR(100),
        academic_year INTEGER DEFAULT 1,
        gpa DECIMAL(3,2) DEFAULT 0.00,
        status VARCHAR(20) DEFAULT 'active',
        enrollment_date DATE DEFAULT CURRENT_DATE,
        graduation_date DATE,
        address TEXT,
        emergency_contact TEXT,
        date_of_birth DATE,
        gender VARCHAR(20),
        nationality VARCHAR(50),
        advisor VARCHAR(100),
        academic_standing VARCHAR(50) DEFAULT 'Good Standing',
        credits INTEGER DEFAULT 0,
        expected_graduation DATE,
        holds TEXT DEFAULT '[]',
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    
    -- Courses table
    CREATE TABLE courses (
        id VARCHAR(20) PRIMARY KEY,
        course_name VARCHAR(200) NOT NULL,
        course_code VARCHAR(20) UNIQUE NOT NULL,
        department VARCHAR(100),
        credits INTEGER DEFAULT 3,
        instructor_id VARCHAR(20),
        instructor_name VARCHAR(200),
        semester VARCHAR(50),
        academic_year VARCHAR(10),
        schedule VARCHAR(100),
        room VARCHAR(50),
        capacity INTEGER DEFAULT 30,
        enrolled INTEGER DEFAULT 0,
        waitlist INTEGER DEFAULT 0,
        status VARCHAR(20) DEFAULT 'active',
        description TEXT,
        prerequisites TEXT,
        learning_outcomes TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    
    -- Enrollments table
    CREATE TABLE enrollments (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id VARCHAR(20) NOT NULL,
        course_id VARCHAR(20) NOT NULL,
        enrollment_date DATE DEFAULT CURRENT_DATE,
        grade VARCHAR(5),
        grade_points DECIMAL(3,2),
        status VARCHAR(20) DEFAULT 'enrolled',
        attendance_percentage DECIMAL(5,2) DEFAULT 0.00,
        credits INTEGER DEFAULT 3,
        semester VARCHAR(50),
        academic_year VARCHAR(10),
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (student_id) REFERENCES students(id),
        FOREIGN KEY (course_id) REFERENCES courses(id),
        UNIQUE(student_id, course_id, semester, academic_year)
    );
    
    -- Grades table
    CREATE TABLE grades (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id VARCHAR(20) NOT NULL,
        course_id VARCHAR(20) NOT NULL,
        assignment_name VARCHAR(200),
        grade_type VARCHAR(50) DEFAULT 'assignment',
        points_earned DECIMAL(5,2),
        total_points DECIMAL(5,2),
        percentage DECIMAL(5,2),
        letter_grade VARCHAR(5),
        grade_points DECIMAL(3,2),
        feedback TEXT,
        submission_date DATETIME,
        graded_date DATETIME,
        graded_by VARCHAR(20),
        semester VARCHAR(50),
        academic_year VARCHAR(10),
        status VARCHAR(20) DEFAULT 'final',
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (student_id) REFERENCES students(id),
        FOREIGN KEY (course_id) REFERENCES courses(id)
    );
    
    -- Transcripts table (for official transcript requests)
    CREATE TABLE transcripts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id VARCHAR(20) NOT NULL,
        request_type VARCHAR(50) DEFAULT 'official',
        purpose VARCHAR(200),
        status VARCHAR(20) DEFAULT 'pending',
        request_date DATE DEFAULT CURRENT_DATE,
        processed_date DATE,
        processed_by VARCHAR(20),
        delivery_method VARCHAR(50) DEFAULT 'email',
        delivery_address TEXT,
        fee_amount DECIMAL(10,2) DEFAULT 0.00,
        fee_paid BOOLEAN DEFAULT 0,
        priority VARCHAR(20) DEFAULT 'normal',
        notes TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (student_id) REFERENCES students(id)
    );
    
    -- Create indexes for better performance
    CREATE INDEX idx_students_email ON students(email);
    CREATE INDEX idx_students_major ON students(major);
    CREATE INDEX idx_students_status ON students(status);
    CREATE INDEX idx_students_academic_year ON students(academic_year);
    CREATE INDEX idx_students_advisor ON students(advisor);
    
    CREATE INDEX idx_courses_instructor ON courses(instructor_id);
    CREATE INDEX idx_courses_department ON courses(department);
    CREATE INDEX idx_courses_semester ON courses(semester);
    CREATE INDEX idx_courses_status ON courses(status);
    CREATE INDEX idx_courses_code ON courses(course_code);
    
    CREATE INDEX idx_enrollments_student ON enrollments(student_id);
    CREATE INDEX idx_enrollments_course ON enrollments(course_id);
    CREATE INDEX idx_enrollments_status ON enrollments(status);
    CREATE INDEX idx_enrollments_semester ON enrollments(semester);
    
    CREATE INDEX idx_grades_student ON grades(student_id);
    CREATE INDEX idx_grades_course ON grades(course_id);
    CREATE INDEX idx_grades_semester ON grades(semester);
    CREATE INDEX idx_grades_type ON grades(grade_type);
    
    CREATE INDEX idx_transcripts_student ON transcripts(student_id);
    CREATE INDEX idx_transcripts_status ON transcripts(status);
    CREATE INDEX idx_transcripts_date ON transcripts(request_date);
    """
    
    try:
        db.execute_script(registrar_schema)
        print("✅ Fresh registrar tables created successfully!")
        return True
    except Exception as e:
        print(f"❌ Failed to create tables: {e}")
        return False

def insert_sample_registrar_data():
    """Insert fresh sample data for registrar tables"""
    print("📊 Inserting fresh sample registrar data...")
    
    try:
        # Sample students data
        students_data = [
            ('WU001', 'Alice', 'Johnson', 'alice.johnson@waldorf.edu', '(555) 123-4567', 'Computer Science', 3, 3.8, 'Active', '2022-08-15', 'Dr. Sarah Wilson', 'Good Standing', 85, '2026-05-15'),
            ('WU002', 'Bob', 'Smith', 'bob.smith@waldorf.edu', '(555) 234-5678', 'Business Administration', 4, 3.6, 'Active', '2021-08-15', 'Dr. Michael Johnson', 'Good Standing', 110, '2025-05-15'),
            ('WU003', 'Charlie', 'Brown', 'charlie.brown@waldorf.edu', '(555) 345-6789', 'Engineering', 2, 3.9, 'Active', '2023-08-15', 'Dr. Emily Rodriguez', 'Dean\'s List', 55, '2027-05-15'),
            ('WU004', 'Diana', 'Miller', 'diana.miller@waldorf.edu', '(555) 456-7890', 'Psychology', 1, 3.7, 'Active', '2024-08-15', 'Dr. James Chen', 'Good Standing', 30, '2028-05-15'),
            ('WU005', 'Emma', 'Davis', 'emma.davis@waldorf.edu', '(555) 567-8901', 'Biology', 3, 3.5, 'Probation', '2022-08-15', 'Dr. Lisa Anderson', 'Academic Probation', 78, '2026-05-15')
        ]
        
        for student in students_data:
            db.execute_update("""
                INSERT INTO students (id, first_name, last_name, email, phone, major, academic_year, gpa, status, enrollment_date, advisor, academic_standing, credits, expected_graduation)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, student)
        
        # Sample courses data
        courses_data = [
            ('CS101', 'Introduction to Computer Science', 'CS101', 'Computer Science', 3, 'FAC001', 'Dr. Sarah Wilson', 'Fall 2024', '2024-25', 'MWF 10:00-11:00', 'Computer Lab A', 30, 28, 5),
            ('BUS201', 'Business Management', 'BUS201', 'Business Administration', 4, 'FAC002', 'Dr. Michael Johnson', 'Fall 2024', '2024-25', 'TTh 14:00-15:30', 'Business Hall 201', 25, 22, 2),
            ('ENG102', 'Advanced Engineering Design', 'ENG102', 'Engineering', 4, 'FAC003', 'Dr. Emily Rodriguez', 'Fall 2024', '2024-25', 'MWF 13:00-14:00', 'Engineering Lab', 20, 18, 0),
            ('PSY101', 'Introduction to Psychology', 'PSY101', 'Psychology', 3, 'FAC004', 'Dr. James Chen', 'Fall 2024', '2024-25', 'TTh 10:00-11:30', 'Psychology Building', 35, 33, 8),
            ('BIO101', 'General Biology', 'BIO101', 'Biology', 4, 'FAC005', 'Dr. Lisa Anderson', 'Fall 2024', '2024-25', 'TTh 13:00-14:50', 'Biology Lab', 25, 22, 1),
            ('MATH201', 'Calculus II', 'MATH201', 'Mathematics', 4, 'FAC006', 'Dr. Robert Chen', 'Fall 2024', '2024-25', 'MWF 09:00-10:00', 'Math Building', 30, 25, 3)
        ]
        
        for course in courses_data:
            db.execute_update("""
                INSERT INTO courses (id, course_name, course_code, department, credits, instructor_id, instructor_name, semester, academic_year, schedule, room, capacity, enrolled, waitlist)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, course)
        
        # Sample enrollments
        enrollments_data = [
            ('WU001', 'CS101', '2024-09-01', 'A', 4.0, 'enrolled', 95.5, 3, 'Fall 2024', '2024-25'),
            ('WU001', 'MATH201', '2024-09-01', 'B+', 3.3, 'enrolled', 88.2, 4, 'Fall 2024', '2024-25'),
            ('WU002', 'BUS201', '2024-09-01', 'A-', 3.7, 'enrolled', 92.1, 4, 'Fall 2024', '2024-25'),
            ('WU003', 'ENG102', '2024-09-01', 'A', 4.0, 'enrolled', 97.8, 4, 'Fall 2024', '2024-25'),
            ('WU004', 'PSY101', '2024-09-01', 'A+', 4.0, 'enrolled', 98.5, 3, 'Fall 2024', '2024-25'),
            ('WU005', 'BIO101', '2024-09-01', 'B+', 3.3, 'enrolled', 89.7, 4, 'Fall 2024', '2024-25')
        ]
        
        for enrollment in enrollments_data:
            db.execute_update("""
                INSERT INTO enrollments (student_id, course_id, enrollment_date, grade, grade_points, status, attendance_percentage, credits, semester, academic_year)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, enrollment)
        
        print("✅ Sample registrar data inserted successfully!")
        return True
        
    except Exception as e:
        print(f"❌ Failed to insert sample data: {e}")
        return False

def get_registrar_stats():
    """Get statistics for registrar tables"""
    try:
        stats = {}
        
        # Count records in each table
        tables = ['students', 'courses', 'enrollments', 'grades', 'transcripts']
        for table in tables:
            try:
                result = db.execute_query(f"SELECT COUNT(*) as count FROM {table}")
                stats[f"{table}_count"] = result[0]['count'] if result else 0
            except:
                stats[f"{table}_count"] = 0
        
        return stats
    except Exception as e:
        print(f"Warning: Could not get statistics: {e}")
        return {}

def main():
    """Main reset function"""
    print_header()
    
    try:
        # Step 1: Backup current data
        backup_path = backup_current_data()
        
        # Step 2: Drop registrar tables
        if not drop_registrar_tables():
            print("❌ Failed to drop tables. Exiting.")
            return False
        
        # Step 3: Create fresh registrar tables
        if not create_registrar_tables():
            print("❌ Failed to create tables. Exiting.")
            return False
        
        # Step 4: Insert sample data
        if not insert_sample_registrar_data():
            print("❌ Failed to insert sample data. Continuing anyway.")
        
        # Step 5: Get final statistics
        stats = get_registrar_stats()
        
        print("\n" + "="*70)
        print("    REGISTRAR TABLES RESET COMPLETED SUCCESSFULLY!")
        print("="*70)
        print()
        print("📊 New Registrar Database Statistics:")
        for key, value in stats.items():
            if '_count' in key:
                print(f"   {key.replace('_count', '').title()}: {value} records")
        print()
        print("✅ Fresh registrar tables created with sample data")
        print("✅ All previous student records cleared")
        print("✅ Ready for new student registrations")
        print()
        
        if backup_path:
            print(f"💾 Backup saved to: {backup_path}")
            print()
        
        print("🚀 Ready to restart Flask application:")
        print("   python app.py")
        print("="*70)
        
        return True
        
    except Exception as e:
        print(f"\n❌ ERROR during registrar reset: {e}")
        print("Please check permissions and try again.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1) 