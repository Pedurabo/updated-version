from database import db
from datetime import datetime, timedelta
from sqlalchemy import DateTime, Integer, String, Text, Boolean, ForeignKey, Date
from sqlalchemy.orm import relationship

class Semester(db.Model):
    __tablename__ = 'semesters'
    
    id = db.Column(Integer, primary_key=True)
    name = db.Column(String(50), nullable=False)  # e.g., "Fall 2024", "Spring 2025"
    start_date = db.Column(Date, nullable=False)
    end_date = db.Column(Date, nullable=False)
    is_current = db.Column(Boolean, default=False)
    created_at = db.Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    enrollments = relationship('StudentEnrollment', back_populates='semester')
    
    def __repr__(self):
        return f'<Semester {self.name}>'
    
    @property
    def is_active(self):
        today = datetime.utcnow().date()
        return self.start_date <= today <= self.end_date

class StudentEnrollment(db.Model):
    __tablename__ = 'student_enrollments'
    
    id = db.Column(Integer, primary_key=True)
    student_id = db.Column(Integer, ForeignKey('students.id'), nullable=False)
    semester_id = db.Column(Integer, ForeignKey('semesters.id'), nullable=False)
    enrollment_date = db.Column(DateTime, default=datetime.utcnow)
    status = db.Column(String(20), default='enrolled')  # enrolled, dropped, graduated
    created_at = db.Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    student = relationship('Student', back_populates='enrollments')
    semester = relationship('Semester', back_populates='enrollments')
    
    def __repr__(self):
        return f'<StudentEnrollment {self.student.student_id} in {self.semester.name}>'

class Book(db.Model):
    __tablename__ = 'books'
    
    id = db.Column(Integer, primary_key=True)
    isbn = db.Column(String(13), unique=True, nullable=False)
    title = db.Column(String(255), nullable=False)
    author = db.Column(String(255), nullable=False)
    publisher = db.Column(String(255))
    publication_year = db.Column(Integer)
    genre = db.Column(String(100))
    description = db.Column(Text)
    total_copies = db.Column(Integer, default=1)
    available_copies = db.Column(Integer, default=1)
    location = db.Column(String(100))
    academic_faculty_id = db.Column(Integer, ForeignKey('academic_faculties.id'))
    academic_department_id = db.Column(Integer, ForeignKey('academic_departments.id'))
    book_type = db.Column(String(50), default='textbook')  # textbook, reference, fiction, etc.
    created_at = db.Column(DateTime, default=datetime.utcnow)
    updated_at = db.Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    academic_faculty = relationship('AcademicFaculty', back_populates='books')
    academic_department = relationship('AcademicDepartment', back_populates='books')
    loans = relationship('Loan', back_populates='book')
    
    def __repr__(self):
        return f'<Book {self.title} by {self.author}>'
    
    @property
    def is_available(self):
        return self.available_copies > 0
    
    @property
    def faculty_name(self):
        return self.academic_faculty.name if self.academic_faculty else 'Unassigned'
    
    @property
    def department_name(self):
        return self.academic_department.name if self.academic_department else 'Unassigned'

class Member(db.Model):
    __tablename__ = 'library_members'
    
    id = db.Column(Integer, primary_key=True)
    member_id = db.Column(String(20), unique=True, nullable=False)
    first_name = db.Column(String(100), nullable=False)
    last_name = db.Column(String(100), nullable=False)
    email = db.Column(String(255), unique=True, nullable=False)
    phone = db.Column(String(20))
    address = db.Column(Text)
    member_type = db.Column(String(50), default='student')  # student, faculty, staff, public
    status = db.Column(String(20), default='active')  # active, suspended, expired
    join_date = db.Column(Date, default=datetime.utcnow().date)
    expiry_date = db.Column(Date)
    max_loans = db.Column(Integer, default=5)
    created_at = db.Column(DateTime, default=datetime.utcnow)
    updated_at = db.Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    loans = relationship('Loan', back_populates='member')
    
    def __repr__(self):
        return f'<Member {self.first_name} {self.last_name}>'
    
    @property
    def full_name(self):
        return f'{self.first_name} {self.last_name}'
    
    @property
    def active_loans_count(self):
        return len([loan for loan in self.loans if loan.status == 'active'])
    
    @property
    def can_borrow(self):
        return (self.status == 'active' and 
                self.active_loans_count < self.max_loans and
                (not self.expiry_date or self.expiry_date > datetime.utcnow().date()))
    
    @property
    def is_enrolled_student(self):
        """Check if this member is an enrolled student in the current semester"""
        if self.member_type != 'student':
            return False
        
        # Find the current semester
        current_semester = Semester.query.filter_by(is_current=True).first()
        if not current_semester:
            return False
        
        # Check if student is enrolled in current semester
        enrollment = StudentEnrollment.query.filter_by(
            student_id=self.id,
            semester_id=current_semester.id,
            status='enrolled'
        ).first()
        
        return enrollment is not None

class Loan(db.Model):
    __tablename__ = 'library_loans'
    
    id = db.Column(Integer, primary_key=True)
    book_id = db.Column(Integer, ForeignKey('books.id'), nullable=False)
    member_id = db.Column(Integer, ForeignKey('library_members.id'), nullable=False)
    loan_date = db.Column(DateTime, default=datetime.utcnow)
    due_date = db.Column(DateTime, nullable=False)
    return_date = db.Column(DateTime)
    status = db.Column(String(20), default='active')  # active, returned, overdue
    fine_amount = db.Column(Integer, default=0)  # in cents
    notes = db.Column(Text)
    created_at = db.Column(DateTime, default=datetime.utcnow)
    updated_at = db.Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    book = relationship('Book', back_populates='loans')
    member = relationship('Member', back_populates='loans')
    
    def __repr__(self):
        return f'<Loan {self.book.title} to {self.member.full_name}>'
    
    @property
    def is_overdue(self):
        if self.status == 'active' and datetime.utcnow() > self.due_date:
            return True
        return False
    
    @property
    def days_overdue(self):
        if self.is_overdue:
            return (datetime.utcnow() - self.due_date).days
        return 0
    
    @property
    def calculated_fine(self):
        if self.is_overdue:
            # $0.25 per day overdue
            return self.days_overdue * 25  # in cents
        return 0

class LibrarySettings(db.Model):
    __tablename__ = 'library_settings'
    
    id = db.Column(Integer, primary_key=True)
    setting_key = db.Column(String(100), unique=True, nullable=False)
    setting_value = db.Column(Text, nullable=False)
    description = db.Column(Text)
    updated_at = db.Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<LibrarySetting {self.setting_key}: {self.setting_value}>' 