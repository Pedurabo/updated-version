from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify, session
from flask_login import login_required
from analytics.ml_engine import ml_engine

bp = Blueprint('student_routes', __name__)

@bp.route('/student/dashboard')
@login_required
def dashboard():
    """Student dashboard with analytics"""
    student_id = session.get('student_id')
    if not student_id:
        flash('Student session invalid. Please log in again.', 'error')
        return redirect(url_for('home'))
    
    # Get student's performance analytics
    analytics = ml_engine.predict_grades({
        'student_id': student_id,
        'attendance_rate': 0.85,  # Example data
        'previous_gpa': 3.2,
        'study_hours': 15,
        'department': 'Computer Science',
        'course_level': 'Advanced'
    })
    
    return render_template('student_dashboard.html',
                         student_name=session.get('student_name'),
                         analytics=analytics)

@bp.route('/student/courses')
@login_required
def courses():
    """Student course management"""
    return render_template('student_courses.html')

@bp.route('/student/grades')
@login_required
def grades():
    """Student grades view"""
    return render_template('student_grades.html')

@bp.route('/student/attendance')
@login_required
def attendance():
    """Student attendance tracking"""
    return render_template('student_attendance.html')

@bp.route('/student/schedule')
@login_required
def schedule():
    """Student schedule/timetable"""
    return render_template('student_timetable.html')

@bp.route('/student/library')
@login_required
def library():
    """Student library access"""
    return render_template('student_library.html')

@bp.route('/student/profile', methods=['GET', 'POST'])
@login_required
def profile():
    """Student profile management"""
    if request.method == 'POST':
        # Handle profile update
        pass
    return render_template('student_profile.html')

@bp.route('/student/support')
@login_required
def support():
    """Student support center"""
    return render_template('student_support.html')

@bp.route('/student/payment')
@login_required
def payment():
    """Student payment portal"""
    return render_template('student_payment_portal.html')

@bp.route('/student/transcript')
@login_required
def transcript():
    """Student transcript view"""
    return render_template('student_transcript.html')

@bp.route('/student/announcements')
@login_required
def announcements():
    """Student announcements"""
    return render_template('student_announcements.html')

# API endpoints
@bp.route('/api/student/performance')
@login_required
def get_performance():
    """Get student performance analytics"""
    student_id = session.get('student_id')
    
    # Get analytics from ML engine
    analytics = ml_engine.predict_dropout_risk({
        'student_id': student_id,
        'attendance_rate': 0.85,
        'previous_gpa': 3.2,
        'study_hours': 15,
        'department': 'Computer Science',
        'course_level': 'Advanced'
    })
    
    return jsonify(analytics)

@bp.route('/api/student/courses')
@login_required
def get_courses():
    """Get student's enrolled courses"""
    student_id = session.get('student_id')
    # Get courses from database
    return jsonify({'courses': []})

@bp.route('/api/student/grades')
@login_required
def get_grades():
    """Get student's grades"""
    student_id = session.get('student_id')
    # Get grades from database
    return jsonify({'grades': []})

@bp.route('/api/student/attendance')
@login_required
def get_attendance():
    """Get student's attendance records"""
    student_id = session.get('student_id')
    # Get attendance from database
    return jsonify({'attendance': []})

@bp.route('/api/student/schedule')
@login_required
def get_schedule():
    """Get student's schedule"""
    student_id = session.get('student_id')
    # Get schedule from database
    return jsonify({'schedule': []})

@bp.route('/api/student/transcript')
@login_required
def get_transcript():
    """Get student's transcript"""
    student_id = session.get('student_id')
    # Get transcript from database
    return jsonify({'transcript': []})

@bp.route('/api/student/announcements')
@login_required
def get_announcements():
    """Get student's announcements"""
    student_id = session.get('student_id')
    # Get announcements from database
    return jsonify({'announcements': []})

@bp.route('/api/student/profile', methods=['GET', 'PUT'])
@login_required
def manage_profile():
    """Manage student profile"""
    student_id = session.get('student_id')
    if request.method == 'PUT':
        # Update profile in database
        pass
    # Get profile from database
    return jsonify({'profile': {}}) 