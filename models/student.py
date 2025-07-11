from database import db
from datetime import datetime
from models.associations import student_courses

class Student(db.Model):
    __tablename__ = 'students'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    student_id = db.Column(db.String(10), unique=True, nullable=False)
    major = db.Column(db.String(50))
    academic_year = db.Column(db.Integer)
    gpa = db.Column(db.Float)
    phone = db.Column(db.String(20))
    address = db.Column(db.Text)
    status = db.Column(db.String(20), default='active')
    enrollment_date = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    user = db.relationship('User', backref=db.backref('student', uselist=False))
    courses = db.relationship('Course', secondary=student_courses, backref='students')
    enrollments = db.relationship('StudentEnrollment', back_populates='student')
    
    def __repr__(self):
        return f'<Student {self.student_id}>'
    
    @property
    def is_enrolled_current_semester(self):
        """Check if student is enrolled in the current semester"""
        from models.library import Semester, StudentEnrollment
        
        current_semester = Semester.query.filter_by(is_current=True).first()
        if not current_semester:
            return False
        
        enrollment = StudentEnrollment.query.filter_by(
            student_id=self.id,
            semester_id=current_semester.id,
            status='enrolled'
        ).first()
        
        return enrollment is not None 