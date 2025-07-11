#!/usr/bin/env python3
"""
Script to populate the library with sample data for testing
"""

import sys
import os
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from app import app, db
from models.library import Semester, StudentEnrollment, Book, Member, Loan, LibrarySettings
from models.faculty import AcademicFaculty, AcademicDepartment
from models.student import Student
from models.user import User
from datetime import datetime, date, timedelta
import random

def create_faculties_and_departments():
    """Create faculties and departments"""
    print("Creating faculties and departments...")
    
    # Check if faculties already exist
    existing_faculties = AcademicFaculty.query.all()
    if existing_faculties:
        print("✅ Faculties already exist, skipping creation...")
        return
    
    faculties_data = [
        {
            'name': 'Faculty of Engineering',
            'code': 'ENG',
            'description': 'Engineering and technology programs',
            'departments': [
                {'name': 'Computer Science', 'code': 'CS'},
                {'name': 'Electrical Engineering', 'code': 'EE'},
                {'name': 'Civil Engineering', 'code': 'CE'},
                {'name': 'Mechanical Engineering', 'code': 'ME'}
            ]
        },
        {
            'name': 'Faculty of Business',
            'code': 'BUS',
            'description': 'Business and management programs',
            'departments': [
                {'name': 'Marketing', 'code': 'MKT'},
                {'name': 'Finance', 'code': 'FIN'},
                {'name': 'Accounting', 'code': 'ACC'},
                {'name': 'Management', 'code': 'MGT'}
            ]
        },
        {
            'name': 'Faculty of Arts and Humanities',
            'code': 'ARTS',
            'description': 'Arts, humanities, and social sciences',
            'departments': [
                {'name': 'English Literature', 'code': 'ENG'},
                {'name': 'Philosophy', 'code': 'PHIL'},
                {'name': 'History', 'code': 'HIST'},
                {'name': 'Psychology', 'code': 'PSYCH'}
            ]
        },
        {
            'name': 'Faculty of Science',
            'code': 'SCI',
            'description': 'Natural sciences and mathematics',
            'departments': [
                {'name': 'Mathematics', 'code': 'MATH'},
                {'name': 'Physics', 'code': 'PHYS'},
                {'name': 'Chemistry', 'code': 'CHEM'},
                {'name': 'Biology', 'code': 'BIO'}
            ]
        },
        {
            'name': 'Faculty of Medicine',
            'code': 'MED',
            'description': 'Medical and health sciences',
            'departments': [
                {'name': 'Medicine', 'code': 'MED'},
                {'name': 'Nursing', 'code': 'NURS'},
                {'name': 'Pharmacy', 'code': 'PHARM'},
                {'name': 'Public Health', 'code': 'PUBH'}
            ]
        }
    ]
    
    for faculty_data in faculties_data:
        faculty = AcademicFaculty(
            name=faculty_data['name'],
            code=faculty_data['code'],
            description=faculty_data['description']
        )
        db.session.add(faculty)
        db.session.flush()  # Get the faculty ID
        
        for dept_data in faculty_data['departments']:
            department = AcademicDepartment(
                name=dept_data['name'],
                code=dept_data['code'],
                faculty_id=faculty.id,
                description=f"Department of {dept_data['name']}"
            )
            db.session.add(department)
    
    db.session.commit()
    print("✅ Faculties and departments created successfully!")

def create_current_semester():
    """Create current semester"""
    print("Creating current semester...")
    
    # Check if current semester already exists
    existing_semester = Semester.query.filter_by(is_current=True).first()
    if existing_semester:
        print("✅ Current semester already exists, skipping creation...")
        return
    
    # Create current semester (Fall 2024)
    current_semester = Semester(
        name='Fall 2024',
        start_date=date(2024, 9, 1),
        end_date=date(2024, 12, 20),
        is_current=True
    )
    db.session.add(current_semester)
    db.session.commit()
    print("✅ Current semester created successfully!")

def create_sample_students_with_enrollment():
    """Create sample students and enroll them in current semester"""
    print("Creating sample students with enrollment...")
    
    # Check if students already exist
    existing_students = Student.query.all()
    if existing_students:
        print("✅ Students already exist, skipping creation...")
        return
    
    # Get current semester
    current_semester = Semester.query.filter_by(is_current=True).first()
    if not current_semester:
        print("❌ No current semester found!")
        return
    
    # Create sample students
    students_data = [
        {'student_id': 'S2024001', 'major': 'Computer Science', 'gpa': 3.8},
        {'student_id': 'S2024002', 'major': 'Electrical Engineering', 'gpa': 3.6},
        {'student_id': 'S2024003', 'major': 'Business Administration', 'gpa': 3.9},
        {'student_id': 'S2024004', 'major': 'Mathematics', 'gpa': 3.7},
        {'student_id': 'S2024005', 'major': 'Psychology', 'gpa': 3.5},
        {'student_id': 'S2024006', 'major': 'Medicine', 'gpa': 3.9},
        {'student_id': 'S2024007', 'major': 'English Literature', 'gpa': 3.4},
        {'student_id': 'S2024008', 'major': 'Physics', 'gpa': 3.8},
        {'student_id': 'S2024009', 'major': 'Accounting', 'gpa': 3.6},
        {'student_id': 'S2024010', 'major': 'Civil Engineering', 'gpa': 3.7}
    ]
    
    for i, student_data in enumerate(students_data):
        # Create user account
        user = User(
            username=f"student{i+1}",
            email=f"student{i+1}@waldorf.edu",
            user_type='student',
            first_name=f"Student{i+1}",
            last_name="Test"
        )
        user.set_password("student123")
        db.session.add(user)
        db.session.flush()
        
        # Create student record
        student = Student(
            user_id=user.id,
            student_id=student_data['student_id'],
            major=student_data['major'],
            academic_year=2024,
            gpa=student_data['gpa'],
            phone=f"+1-555-{1000+i:04d}",
            address=f"Student Address {i+1}, University City, UC 12345"
        )
        db.session.add(student)
        db.session.flush()
        
        # Create library member
        member = Member(
            member_id=student_data['student_id'],
            first_name=f"Student{i+1}",
            last_name="Test",
            email=f"student{i+1}@waldorf.edu",
            phone=f"+1-555-{1000+i:04d}",
            member_type='student',
            status='active',
            max_loans=5
        )
        db.session.add(member)
        
        # Enroll in current semester
        enrollment = StudentEnrollment(
            student_id=student.id,
            semester_id=current_semester.id,
            status='enrolled'
        )
        db.session.add(enrollment)
    
    db.session.commit()
    print("✅ Sample students created and enrolled successfully!")

def create_sample_books():
    """Create sample books organized by faculty and department"""
    print("Creating sample books...")
    
    # Check if books already exist
    existing_books = Book.query.all()
    if existing_books:
        print("✅ Books already exist, skipping creation...")
        return
    
    # Get faculties and departments
    faculties = AcademicFaculty.query.all()
    departments = AcademicDepartment.query.all()
    
    # Sample books data organized by department
    books_data = [
        # Computer Science
        {'title': 'Introduction to Algorithms', 'author': 'Thomas H. Cormen', 'isbn': '9780262033848', 'department': 'CS', 'book_type': 'textbook'},
        {'title': 'Design Patterns', 'author': 'Erich Gamma', 'isbn': '9780201633610', 'department': 'CS', 'book_type': 'reference'},
        {'title': 'Clean Code', 'author': 'Robert C. Martin', 'isbn': '9780132350884', 'department': 'CS', 'book_type': 'textbook'},
        {'title': 'The Pragmatic Programmer', 'author': 'Andrew Hunt', 'isbn': '9780201616224', 'department': 'CS', 'book_type': 'reference'},
        
        # Electrical Engineering
        {'title': 'Electric Circuits', 'author': 'James W. Nilsson', 'isbn': '9780133760033', 'department': 'EE', 'book_type': 'textbook'},
        {'title': 'Digital Design', 'author': 'M. Morris Mano', 'isbn': '9780132774208', 'department': 'EE', 'book_type': 'textbook'},
        {'title': 'Microelectronic Circuits', 'author': 'Adel S. Sedra', 'isbn': '9780199339136', 'department': 'EE', 'book_type': 'textbook'},
        
        # Business
        {'title': 'Principles of Marketing', 'author': 'Philip Kotler', 'isbn': '9780133795028', 'department': 'MKT', 'book_type': 'textbook'},
        {'title': 'Financial Management', 'author': 'Eugene F. Brigham', 'isbn': '9781305632295', 'department': 'FIN', 'book_type': 'textbook'},
        {'title': 'Managerial Accounting', 'author': 'Ray H. Garrison', 'isbn': '9780078025661', 'department': 'ACC', 'book_type': 'textbook'},
        {'title': 'Strategic Management', 'author': 'Fred R. David', 'isbn': '9780134167848', 'department': 'MGT', 'book_type': 'textbook'},
        
        # Arts and Humanities
        {'title': 'The Great Gatsby', 'author': 'F. Scott Fitzgerald', 'isbn': '9780743273565', 'department': 'ENG', 'book_type': 'fiction'},
        {'title': '1984', 'author': 'George Orwell', 'isbn': '9780451524935', 'department': 'ENG', 'book_type': 'fiction'},
        {'title': 'A Brief History of Time', 'author': 'Stephen Hawking', 'isbn': '9780553380163', 'department': 'PHYS', 'book_type': 'reference'},
        {'title': 'The Republic', 'author': 'Plato', 'isbn': '9780872201361', 'department': 'PHIL', 'book_type': 'textbook'},
        
        # Science
        {'title': 'Calculus: Early Transcendentals', 'author': 'James Stewart', 'isbn': '9781285741550', 'department': 'MATH', 'book_type': 'textbook'},
        {'title': 'University Physics', 'author': 'Hugh D. Young', 'isbn': '9780321973610', 'department': 'PHYS', 'book_type': 'textbook'},
        {'title': 'Organic Chemistry', 'author': 'John McMurry', 'isbn': '9781305080485', 'department': 'CHEM', 'book_type': 'textbook'},
        {'title': 'Biology: The Unity and Diversity of Life', 'author': 'Cecie Starr', 'isbn': '9781305250659', 'department': 'BIO', 'book_type': 'textbook'},
        
        # Medicine
        {'title': 'Gray\'s Anatomy', 'author': 'Henry Gray', 'isbn': '9780702052309', 'department': 'MED', 'book_type': 'reference'},
        {'title': 'Harrison\'s Principles of Internal Medicine', 'author': 'Dennis L. Kasper', 'isbn': '9780071802154', 'department': 'MED', 'book_type': 'reference'},
        {'title': 'Nursing: A Concept-Based Approach', 'author': 'Pearson Education', 'isbn': '9780134616804', 'department': 'NURS', 'book_type': 'textbook'},
        {'title': 'Pharmacology: An Introduction', 'author': 'Henry Hitner', 'isbn': '9780073520866', 'department': 'PHARM', 'book_type': 'textbook'}
    ]
    
    for book_data in books_data:
        # Find department
        department = AcademicDepartment.query.filter_by(code=book_data['department']).first()
        faculty = department.faculty if department else None
        
        book = Book(
            isbn=book_data['isbn'],
            title=book_data['title'],
            author=book_data['author'],
            publisher='Various Publishers',
            publication_year=random.randint(2010, 2024),
            genre='Academic',
            description=f"Academic book for {book_data['department']} department",
            total_copies=random.randint(2, 5),
            available_copies=random.randint(1, 3),
            location=f"Shelf {random.randint(1, 10)}",
            academic_faculty_id=faculty.id if faculty else None,
            academic_department_id=department.id if department else None,
            book_type=book_data['book_type']
        )
        db.session.add(book)
    
    db.session.commit()
    print("✅ Sample books created successfully!")

def create_library_settings():
    """Create library settings"""
    print("Creating library settings...")
    
    # Check if settings already exist
    existing_settings = LibrarySettings.query.all()
    if existing_settings:
        print("✅ Library settings already exist, skipping creation...")
        return
    
    settings = [
        {'key': 'loan_duration_days', 'value': '14', 'description': 'Default loan duration in days'},
        {'key': 'max_books_per_student', 'value': '5', 'description': 'Maximum books a student can borrow'},
        {'key': 'fine_per_day_cents', 'value': '25', 'description': 'Fine amount per day overdue (in cents)'},
        {'key': 'library_name', 'value': 'Waldorf University Library', 'description': 'Library name'},
        {'key': 'enrollment_required', 'value': 'true', 'description': 'Require current semester enrollment for students'},
        {'key': 'librarian_email', 'value': 'librarian@waldorf.edu', 'description': 'Librarian contact email'}
    ]
    
    for setting in settings:
        library_setting = LibrarySettings(
            setting_key=setting['key'],
            setting_value=setting['value'],
            description=setting['description']
        )
        db.session.add(library_setting)
    
    db.session.commit()
    print("✅ Library settings created successfully!")

def create_library_user():
    """Create library user account"""
    print("Creating library user account...")
    
    # Check if library user already exists
    existing_user = User.query.filter_by(username='librarian').first()
    if existing_user:
        print("✅ Library user already exists, skipping creation...")
        return
    
    # Create library user
    library_user = User(
        username='librarian',
        email='librarian@waldorf.edu',
        user_type='librarian',
        first_name='Library',
        last_name='Manager'
    )
    library_user.set_password("library123")
    db.session.add(library_user)
    db.session.commit()
    print("✅ Library user created successfully!")
    print("📧 Username: librarian")
    print("🔑 Password: library123")

def main():
    """Main function to populate the database"""
    with app.app_context():
        print("🚀 Starting database population...")
        
        try:
            # Create faculties and departments
            create_faculties_and_departments()
            
            # Create current semester
            create_current_semester()
            
            # Create sample students with enrollment
            create_sample_students_with_enrollment()
            
            # Create sample books
            create_sample_books()
            
            # Create library settings
            create_library_settings()
            
            # Create library user
            create_library_user()
            
            print("\n🎉 Database population completed successfully!")
            print("\n📋 Summary:")
            print("   • Faculties and departments created")
            print("   • Current semester (Fall 2024) created")
            print("   • Sample students enrolled in current semester")
            print("   • Sample books organized by faculty/department")
            print("   • Library settings configured")
            print("   • Library user account created")
            print("\n🔑 Library Login Credentials:")
            print("   Username: librarian")
            print("   Password: library123")
            print("\n👥 Student Login Credentials:")
            print("   Username: student1, student2, etc.")
            print("   Password: student123")
            print("\n🌐 Access the library at: http://localhost:5000/library/dashboard")
            
        except Exception as e:
            print(f"❌ Error during database population: {e}")
            db.session.rollback()
            raise

if __name__ == '__main__':
    main() 