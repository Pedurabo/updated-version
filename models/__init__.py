"""
Models package for Waldorf University Management System
"""

from .student import Student
from .course import Course
from .faculty import Faculty, AcademicFaculty, AcademicDepartment
from .library import *
from .user import User
from .associations import student_courses 