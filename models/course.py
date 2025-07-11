from database import db
from models.associations import student_courses

class Course(db.Model):
    __tablename__ = 'courses'
    
    id = db.Column(db.Integer, primary_key=True)
    course_code = db.Column(db.String(10), unique=True, nullable=False)
    course_name = db.Column(db.String(100), nullable=False)
    department = db.Column(db.String(50))
    credits = db.Column(db.Integer)
    instructor_id = db.Column(db.Integer, db.ForeignKey('faculty.id'))
    capacity = db.Column(db.Integer, default=30)
    enrolled = db.Column(db.Integer, default=0)
    schedule = db.Column(db.String(50))
    room = db.Column(db.String(20))
    description = db.Column(db.Text)
    
    def __repr__(self):
        return f'<Course {self.course_code}>' 