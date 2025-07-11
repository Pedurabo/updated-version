from database import db
from datetime import datetime
from sqlalchemy import DateTime, Integer, String, Text, Boolean, ForeignKey, Date
from sqlalchemy.orm import relationship

# Academic Faculty/Department Structure
class AcademicFaculty(db.Model):
    __tablename__ = 'academic_faculties'
    
    id = db.Column(Integer, primary_key=True)
    name = db.Column(String(100), nullable=False)
    code = db.Column(String(10), unique=True, nullable=False)
    description = db.Column(Text)
    created_at = db.Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    departments = relationship('AcademicDepartment', back_populates='faculty')
    books = relationship('Book', back_populates='academic_faculty')
    
    def __repr__(self):
        return f'<AcademicFaculty {self.name}>'

class AcademicDepartment(db.Model):
    __tablename__ = 'academic_departments'
    
    id = db.Column(Integer, primary_key=True)
    name = db.Column(String(100), nullable=False)
    code = db.Column(String(10), unique=True, nullable=False)
    faculty_id = db.Column(Integer, ForeignKey('academic_faculties.id'), nullable=False)
    description = db.Column(Text)
    created_at = db.Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    faculty = relationship('AcademicFaculty', back_populates='departments')
    books = relationship('Book', back_populates='academic_department')
    
    def __repr__(self):
        return f'<AcademicDepartment {self.name}>'

# Individual Faculty Member Model
class Faculty(db.Model):
    __tablename__ = 'faculty'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    faculty_id = db.Column(db.String(10), unique=True, nullable=False)
    department = db.Column(db.String(50))
    title = db.Column(db.String(50))
    phone = db.Column(db.String(20))
    office = db.Column(db.String(20))
    specialization = db.Column(db.String(100))
    hire_date = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    user = db.relationship('User', backref=db.backref('faculty', uselist=False))
    courses = db.relationship('Course', backref='instructor')
    
    def __repr__(self):
        return f'<Faculty {self.faculty_id}>' 