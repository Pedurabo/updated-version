import os
from flask_mail import Mail, Message
from threading import Thread
from datetime import datetime
from jinja2 import Template
from flask import current_app

# Email configuration
mail = Mail()

def init_mail(app):
    """Initialize email configuration"""
    app.config.update(
        MAIL_SERVER = os.getenv('MAIL_SERVER', 'smtp.gmail.com'),
        MAIL_PORT = int(os.getenv('MAIL_PORT', 587)),
        MAIL_USE_TLS = os.getenv('MAIL_USE_TLS', True),
        MAIL_USERNAME = os.getenv('MAIL_USERNAME'),
        MAIL_PASSWORD = os.getenv('MAIL_PASSWORD'),
        MAIL_DEFAULT_SENDER = os.getenv('MAIL_DEFAULT_SENDER', 'noreply@waldorf.edu')
    )
    mail.init_app(app)

def send_async_email(app, msg):
    """Send email asynchronously"""
    with app.app_context():
        mail.send(msg)

def send_email(subject, recipients, template_name, **kwargs):
    """Send email using template"""
    app = current_app._get_current_object()
    msg = Message(subject, recipients=recipients)
    
    # Load template
    template = get_email_template(template_name)
    msg.html = template.render(**kwargs)
    
    # Send asynchronously
    Thread(target=send_async_email, args=(app, msg)).start()

def get_email_template(template_name):
    """Get email template by name"""
    templates = {
        'welcome': Template("""
            <h1>Welcome to Waldorf University!</h1>
            <p>Dear {{ name }},</p>
            <p>Welcome to Waldorf University's online portal. Your account has been successfully created.</p>
            <p>Your login credentials:</p>
            <ul>
                <li>Username: {{ username }}</li>
                <li>Password: {{ password }}</li>
            </ul>
            <p>Please change your password upon first login.</p>
        """),
        
        'grade_update': Template("""
            <h1>Grade Update Notification</h1>
            <p>Dear {{ student_name }},</p>
            <p>A new grade has been posted for {{ course_name }}:</p>
            <ul>
                <li>Assignment: {{ assignment_name }}</li>
                <li>Grade: {{ grade }}</li>
                <li>Posted by: {{ faculty_name }}</li>
                <li>Date: {{ date }}</li>
            </ul>
        """),
        
        'payment_confirmation': Template("""
            <h1>Payment Confirmation</h1>
            <p>Dear {{ student_name }},</p>
            <p>Your payment has been successfully processed:</p>
            <ul>
                <li>Amount: ${{ amount }}</li>
                <li>Transaction ID: {{ transaction_id }}</li>
                <li>Date: {{ date }}</li>
                <li>Payment Method: {{ payment_method }}</li>
            </ul>
            <p>Current Balance: ${{ balance }}</p>
        """),
        
        'course_enrollment': Template("""
            <h1>Course Enrollment Confirmation</h1>
            <p>Dear {{ student_name }},</p>
            <p>You have been successfully enrolled in the following course:</p>
            <ul>
                <li>Course: {{ course_name }}</li>
                <li>Instructor: {{ instructor_name }}</li>
                <li>Schedule: {{ schedule }}</li>
                <li>Room: {{ room }}</li>
            </ul>
        """),
        
        'library_due': Template("""
            <h1>Library Book Due Reminder</h1>
            <p>Dear {{ name }},</p>
            <p>This is a reminder that the following items are due soon:</p>
            <ul>
            {% for item in items %}
                <li>{{ item.title }} - Due: {{ item.due_date }}</li>
            {% endfor %}
            </ul>
        """),
        
        'research_update': Template("""
            <h1>Research Project Update</h1>
            <p>Dear {{ researcher_name }},</p>
            <p>Update for project: {{ project_title }}</p>
            <ul>
                <li>Status: {{ status }}</li>
                <li>Update: {{ update_message }}</li>
                <li>Next Review: {{ next_review_date }}</li>
            </ul>
        """)
    }
    
    return templates.get(template_name)

# Notification Functions

def send_welcome_email(user):
    """Send welcome email to new user"""
    send_email(
        'Welcome to Waldorf University',
        [user['email']],
        'welcome',
        name=user['name'],
        username=user['username'],
        password=user['initial_password']
    )

def notify_grade_update(student, course, assignment, grade):
    """Notify student of grade update"""
    send_email(
        'Grade Update Notification',
        [student['email']],
        'grade_update',
        student_name=student['name'],
        course_name=course['name'],
        assignment_name=assignment['name'],
        grade=grade,
        faculty_name=course['instructor'],
        date=datetime.now().strftime('%B %d, %Y')
    )

def send_payment_confirmation(student, payment):
    """Send payment confirmation email"""
    send_email(
        'Payment Confirmation',
        [student['email']],
        'payment_confirmation',
        student_name=student['name'],
        amount=payment['amount'],
        transaction_id=payment['transaction_id'],
        date=payment['date'],
        payment_method=payment['method'],
        balance=payment['remaining_balance']
    )

def notify_course_enrollment(student, course):
    """Send course enrollment confirmation"""
    send_email(
        'Course Enrollment Confirmation',
        [student['email']],
        'course_enrollment',
        student_name=student['name'],
        course_name=course['name'],
        instructor_name=course['instructor'],
        schedule=course['schedule'],
        room=course['room']
    )

def send_library_due_reminder(user, items):
    """Send library due date reminder"""
    send_email(
        'Library Items Due Soon',
        [user['email']],
        'library_due',
        name=user['name'],
        items=items
    )

def notify_research_update(researcher, project, update):
    """Send research project update notification"""
    send_email(
        'Research Project Update',
        [researcher['email']],
        'research_update',
        researcher_name=researcher['name'],
        project_title=project['title'],
        status=project['status'],
        update_message=update['message'],
        next_review_date=update['next_review']
    )

# Bulk Notification Functions

def send_bulk_notifications(notification_type, recipients, **kwargs):
    """Send bulk notifications"""
    for recipient in recipients:
        if notification_type == 'grade':
            notify_grade_update(recipient, **kwargs)
        elif notification_type == 'payment':
            send_payment_confirmation(recipient, **kwargs)
        elif notification_type == 'enrollment':
            notify_course_enrollment(recipient, **kwargs)
        elif notification_type == 'library':
            send_library_due_reminder(recipient, **kwargs)
        elif notification_type == 'research':
            notify_research_update(recipient, **kwargs) 