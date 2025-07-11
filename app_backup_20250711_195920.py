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
    return render_template('hr_dashboard.html')

@app.route('/hr/employees')
def hr_employees():
    return render_template('hr_employees.html')

@app.route('/hr/recruitment')
def hr_recruitment():
    return render_template('hr_recruitment.html')

@app.route('/hr/payroll')
def hr_payroll():
    return render_template('hr_payroll.html')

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