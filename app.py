#!/usr/bin/env python3
"""
Waldorf Colleges and Universities Management System - Web Application
"""

import os
import sys
import logging
from logging.handlers import RotatingFileHandler
from datetime import datetime

# Add the current directory to Python path
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, session
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from database import db, init_app
from models.user import User
from models.library import Book, Member, Loan, LibrarySettings

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    print("python-dotenv not found, using default environment variables")

def create_app():
    app = Flask(__name__)
    app.secret_key = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
    
    # Database configuration
    if os.getenv('DB_MODE', 'sqlite') == 'postgresql':
        app.config['SQLALCHEMY_DATABASE_URI'] = f"postgresql://{os.getenv('DB_USER', 'postgres')}:{os.getenv('DB_PASSWORD', '')}@{os.getenv('DB_HOST', 'localhost')}:{os.getenv('DB_PORT', '5432')}/{os.getenv('DB_NAME', 'waldorf_db')}"
    else:
        app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///waldorf_university.db'
    
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    # Initialize extensions
    init_app(app)
    
    # Initialize Flask-Login
    login_manager = LoginManager()
    login_manager.init_app(app)
    login_manager.login_view = 'home'
    login_manager.login_message = 'Please log in to access this page.'
    
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    
    # Use Flask's built-in logger
    app.logger.setLevel(logging.INFO)

    # Register error handlers
    @app.errorhandler(404)
    def not_found_error(error):
        return render_template('errors/404.html'), 404

    @app.errorhandler(500)
    def internal_error(error):
        db.session.rollback()
        app.logger.error('Server Error: %s', str(error))
        return render_template('errors/500.html'), 500
    
    # Disable SSO (not configured)
    app.config['SSO_ENABLED'] = False
    
    # Register blueprints
    from library_routes import library_bp
    app.register_blueprint(library_bp, url_prefix='/library')
    
    return app

app = create_app()

@app.route('/', methods=['GET', 'POST'])
def home():
    """Main homepage with integrated login"""
    if current_user.is_authenticated:
        return redirect(url_for(f'{current_user.user_type}_dashboard'))
        
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        
        user = User.query.filter_by(username=username).first()
        
        if user and user.check_password(password):
            login_user(user)
            user.last_login = datetime.utcnow()
            db.session.commit()
            
            flash(f'Welcome back, {user.full_name}!', 'success')
            return redirect(url_for(f'{user.user_type}_dashboard'))
        else:
            flash('Invalid credentials. Please try again.', 'error')
    
    return render_template('dashboard.html', sso_enabled=app.config['SSO_ENABLED'])

# Academic Affairs Routes
@app.route('/academic/dashboard')
def academic_dashboard():
    return render_template('academic_dashboard.html')

@app.route('/academic/courses')
def academic_courses():
    return render_template('academic_courses.html')

@app.route('/academic/curriculum')
def academic_curriculum():
    return render_template('academic_curriculum.html')

@app.route('/academic/faculty')
def academic_faculty():
    return render_template('academic_faculty.html')

# Student Affairs Routes
@app.route('/student-affairs/dashboard')
def student_affairs_dashboard():
    return render_template('student_affairs_dashboard.html')

@app.route('/student-affairs/students')
def student_affairs_students():
    return render_template('student_affairs_students.html')

@app.route('/student-affairs/counseling')
def student_affairs_counseling():
    return render_template('student_affairs_counseling.html')

# Finance Routes
@app.route('/finance/dashboard')
def finance_dashboard():
    return render_template('finance_dashboard.html')

@app.route('/finance/transactions')
def finance_transactions():
    return render_template('finance_transactions.html')

@app.route('/finance/budget')
def finance_budget():
    return render_template('finance_budget.html')

@app.route('/finance/reports')
def finance_reports():
    return render_template('finance_reports.html')

# HR Routes
@app.route('/hr/dashboard')
def hr_dashboard():
    return render_template('hr_dashboard.html', user=current_user)

@app.route('/hr/employees')
def hr_employees():
    return render_template('hr_employees.html')

@app.route('/hr/recruitment')
def hr_recruitment():
    return render_template('hr_recruitment.html')

@app.route('/hr/payroll')
def hr_payroll():
    return render_template('hr_payroll.html')

@app.route('/hr/report')
def hr_report():
    # For demo, return a modern HTML report (could be replaced with Jinja template or real data)
    return '''
    <div style="padding:1rem;">
        <div style="display:flex; gap:2rem; align-items:center; flex-wrap:wrap;">
            <div style="flex:1; min-width:220px;">
                <h3 style="color:#4facfe; margin-bottom:0.5rem;">Employee Overview</h3>
                <ul style="list-style:none; padding:0; color:#fff;">
                    <li><b>Total Employees:</b> 120</li>
                    <li><b>Active:</b> 110</li>
                    <li><b>On Leave:</b> 7</li>
                    <li><b>New Hires (This Year):</b> 15</li>
                </ul>
            </div>
            <div style="flex:1; min-width:220px; text-align:center;">
                <canvas id=\'hrChart\' width=\'200\' height=\'120\'></canvas>
            </div>
        </div>
        <hr style="margin:2rem 0; border-color:#333;">
        <h3 style="color:#4facfe; margin-bottom:1rem;">Recent Hires</h3>
        <table style="width:100%; border-collapse:collapse; color:#fff;">
            <thead>
                <tr style="background:#222;">
                    <th style="padding:0.5rem; border-bottom:1px solid #333;">Name</th>
                    <th style="padding:0.5rem; border-bottom:1px solid #333;">Position</th>
                    <th style="padding:0.5rem; border-bottom:1px solid #333;">Department</th>
                    <th style="padding:0.5rem; border-bottom:1px solid #333;">Start Date</th>
                </tr>
            </thead>
            <tbody>
                <tr><td>Jane Doe</td><td>HR Manager</td><td>Human Resources</td><td>2025-03-01</td></tr>
                <tr><td>John Smith</td><td>Payroll Specialist</td><td>Finance</td><td>2025-02-15</td></tr>
                <tr><td>Emily Brown</td><td>Recruiter</td><td>Human Resources</td><td>2025-01-20</td></tr>
            </tbody>
        </table>
    </div>
    <script src=\'https://cdn.jsdelivr.net/npm/chart.js\'></script>
    <script>
    // Render a simple chart in the modal
    const ctx = document.getElementById('hrChart').getContext('2d');
    new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: ['Active', 'On Leave', 'Vacant'],
            datasets: [{
                data: [110, 7, 3],
                backgroundColor: ['#4facfe', '#fa709a', '#b0b0b0'],
                borderWidth: 0
            }]
        },
        options: {
            plugins: { legend: { labels: { color: '#fff', font: { size: 14 } } } },
            cutout: '70%',
            responsive: false
        }
    });
    </script>
    '''

# Enhanced HR Routes
@app.route('/hr/recruitment-data')
def hr_recruitment_data():
    """API endpoint for recruitment data"""
    recruitment_data = {
        'job_postings': [
            {
                'id': 1,
                'title': 'Software Engineer',
                'department': 'IT',
                'openings': 3,
                'status': 'Open',
                'posted_date': '2024-07-01',
                'salary_range': '$80,000 - $120,000',
                'description': 'Responsible for developing and maintaining university software systems.',
                'requirements': 'BSc in Computer Science, 2+ years experience, Python/JS skills'
            },
            {
                'id': 2,
                'title': 'HR Assistant',
                'department': 'Human Resources',
                'openings': 1,
                'status': 'Closed',
                'posted_date': '2024-06-15',
                'salary_range': '$45,000 - $60,000',
                'description': 'Assist with HR operations, onboarding, and employee records.',
                'requirements': 'BSc in HR or related, strong communication skills'
            },
            {
                'id': 3,
                'title': 'Assistant Professor - Computer Science',
                'department': 'Academic Affairs',
                'openings': 2,
                'status': 'Open',
                'posted_date': '2024-07-05',
                'salary_range': '$90,000 - $130,000',
                'description': 'Teach undergraduate and graduate courses in computer science.',
                'requirements': 'PhD in Computer Science, teaching experience preferred'
            },
            {
                'id': 4,
                'title': 'IT Support Specialist',
                'department': 'Information Technology',
                'openings': 1,
                'status': 'Open',
                'posted_date': '2024-07-08',
                'salary_range': '$50,000 - $70,000',
                'description': 'Provide technical support for campus IT systems.',
                'requirements': 'BSc in IT or related, troubleshooting skills, customer service'
            }
        ],
        'applications': [
            {
                'id': 1,
                'candidate_name': 'John Smith',
                'position': 'Software Engineer',
                'status': 'Pending',
                'applied_date': '2024-07-10',
                'experience': '5 years',
                'skills': ['Python', 'JavaScript', 'React']
            },
            {
                'id': 2,
                'candidate_name': 'Sarah Johnson',
                'position': 'HR Assistant',
                'status': 'Reviewing',
                'applied_date': '2024-07-08',
                'experience': '3 years',
                'skills': ['HR Management', 'Communication', 'MS Office']
            }
        ],
        'interviews': [
            {
                'id': 1,
                'candidate_name': 'John Smith',
                'position': 'Software Engineer',
                'date': '2024-07-15',
                'time': '2:00 PM',
                'interviewer': 'Dr. Jane Doe',
                'status': 'Scheduled'
            }
        ]
    }
    return jsonify(recruitment_data)

@app.route('/hr/payroll-data')
def hr_payroll_data():
    """API endpoint for payroll data"""
    payroll_data = {
        'summary': {
            'total_payroll': '$4,250,000',
            'average_salary': '$85,000',
            'benefits_cost': '$850,000',
            'employee_count': 150
        },
        'employees': [
            {
                'name': 'Jane Doe',
                'department': 'HR',
                'position': 'Manager',
                'base_salary': '$8,500',
                'benefits': '$1,700',
                'total': '$10,200'
            },
            {
                'name': 'John Smith',
                'department': 'IT',
                'position': 'Engineer',
                'base_salary': '$7,200',
                'benefits': '$1,440',
                'total': '$8,640'
            },
            {
                'name': 'Emily Brown',
                'department': 'Finance',
                'position': 'Analyst',
                'base_salary': '$6,800',
                'benefits': '$1,360',
                'total': '$8,160'
            }
        ]
    }
    return jsonify(payroll_data)

@app.route('/hr/analytics-data')
def hr_analytics_data():
    """API endpoint for HR analytics data"""
    analytics_data = {
        'employee_distribution': {
            'labels': ['Faculty', 'Administrative', 'Support Staff', 'Management'],
            'data': [85, 45, 15, 5]
        },
        'hiring_trends': {
            'labels': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul'],
            'data': [5, 8, 12, 6, 9, 15, 12]
        },
        'metrics': {
            'retention_rate': '95%',
            'avg_time_to_hire': '15 days',
            'total_payroll': '$4.2M',
            'open_positions': 8
        }
    }
    return jsonify(analytics_data)

@app.route('/hr/add-employee', methods=['POST'])
def hr_add_employee():
    """API endpoint to add new employee"""
    try:
        data = request.get_json()
        # In a real application, you would save this to the database
        # For demo purposes, we'll just return success
        return jsonify({
            'success': True,
            'message': 'Employee added successfully!',
            'employee_id': 12345
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Error adding employee: {str(e)}'
        }), 400

@app.route('/hr/generate-report/<report_type>')
def hr_generate_report(report_type):
    """API endpoint to generate HR reports"""
    reports = {
        'employee': {
            'title': 'Employee Report',
            'data': {
                'total_employees': 150,
                'active_employees': 145,
                'on_leave': 5,
                'departments': ['IT', 'HR', 'Finance', 'Academic', 'Student Affairs']
            }
        },
        'payroll': {
            'title': 'Payroll Report',
            'data': {
                'total_payroll': '$4,250,000',
                'average_salary': '$85,000',
                'highest_salary': '$150,000',
                'lowest_salary': '$45,000'
            }
        },
        'recruitment': {
            'title': 'Recruitment Report',
            'data': {
                'open_positions': 8,
                'applications_received': 45,
                'interviews_scheduled': 12,
                'hires_this_month': 5
            }
        },
        'turnover': {
            'title': 'Turnover Analysis',
            'data': {
                'retention_rate': '95%',
                'voluntary_turnover': '3%',
                'involuntary_turnover': '2%',
                'avg_tenure': '4.5 years'
            }
        },
        'diversity': {
            'title': 'Diversity Report',
            'data': {
                'gender_distribution': {'Male': '45%', 'Female': '55%'},
                'age_groups': {'20-30': '25%', '31-40': '35%', '41-50': '30%', '50+': '10%'},
                'ethnicity': {'White': '60%', 'Hispanic': '15%', 'Black': '12%', 'Asian': '10%', 'Other': '3%'}
            }
        },
        'performance': {
            'title': 'Performance Report',
            'data': {
                'excellent_performers': '25%',
                'good_performers': '60%',
                'needs_improvement': '10%',
                'under_performing': '5%'
            }
        }
    }
    
    if report_type in reports:
        return jsonify(reports[report_type])
    else:
        return jsonify({'error': 'Report type not found'}), 404

# IT Routes
@app.route('/it/dashboard')
def it_dashboard():
    return render_template('it_dashboard.html')

@app.route('/it/support')
def it_support():
    return render_template('it_support.html')

@app.route('/it/systems')
def it_systems():
    return render_template('it_systems.html')

# Utility Routes
@app.route('/analytics')
def analytics():
    return render_template('analytics_dashboard.html')

@app.route('/settings')
def settings():
    return render_template('settings.html', user=current_user)

@app.route('/help')
def help():
    return render_template('help.html')

@app.route('/notifications')
def notifications():
    return render_template('notifications.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out successfully.', 'success')
    return redirect(url_for('home'))

if __name__ == '__main__':
    with app.app_context():
        # Create database tables
        db.create_all()
        
        # Create default admin user if it doesn't exist
        admin = User.query.filter_by(username='admin').first()
        if not admin:
            admin = User(
                username='admin',
                email='admin@waldorf.edu',
                user_type='admin',
                first_name='Admin',
                last_name='User'
            )
            admin.set_password('admin')  # Change this in production!
            db.session.add(admin)
            db.session.commit()
            print("Created default admin user")
    
    print("🚀 Starting Waldorf Management System Web Server...")
    print("🌐 Open Chrome and go to: http://localhost:5000")
    print("🛑 Press Ctrl+C to stop the server")
    app.run(debug=False)