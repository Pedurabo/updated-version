# Waldorf Colleges and Universities Management System

A comprehensive university management system with modern UI and integrated functionality across all departments.

## 🎓 System Overview

The Waldorf Colleges and Universities Management System is a full-featured academic management platform that seamlessly integrates student services, faculty management, administrative functions, and institutional operations.

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Virtual Environment (recommended)
- PostgreSQL (for production)
- Redis (for session management)

### Installation

1. **Clone the repository**:
```bash
git clone <repository-url>
cd waldorf-universities
```

2. **Set up virtual environment**:
```bash
python -m venv venv
.\venv\Scripts\activate  # Windows
source venv/bin/activate # Unix/MacOS
```

3. **Install dependencies**:
```bash
pip install -r requirements.txt
```

4. **Initialize database**:
```bash
python init_database.py
```

### Running the Application

1. **Development Mode**:
```bash
.\start_dev.bat  # Windows
./start_dev.sh   # Unix/MacOS
```
The development server will start at `http://localhost:5000`

2. **Production Mode**:
```bash
.\start_prod.bat  # Windows
./start_prod.sh   # Unix/MacOS
```

3. **Default Login Credentials**:
- Student: `alice123/student123`
- Faculty: `prof001/faculty123`
- Admin: `admin001/admin123`

## 🌟 Features

### 👨‍🎓 Student Portal
- **Course Management**
  - Real-time enrollment with waitlist support
  - Interactive course catalog with advanced search
  - Prerequisites verification
  - Credit hour tracking
  - Schedule planning tools

- **Academic Records**
  - Comprehensive grade reports
  - Official transcript generation
  - Attendance tracking
  - Degree progress monitoring
  - Academic standing updates

- **Financial Management**
  - Tuition payment processing
  - Financial aid tracking
  - Scholarship management
  - Payment plans
  - Transaction history

### 👨‍🏫 Faculty Portal
- **Course Administration**
  - Grade submission
  - Attendance tracking
  - Course materials management
  - Student performance analytics
  - Office hours scheduling

### 📊 Administrative Departments
- **Admissions**: Application processing, enrollment tracking
- **Registrar**: Course scheduling, academic records
- **Finance**: Student accounts, payment processing
- **Library**: Resource catalog, digital collections
- **Campus Services**: Facility management, events
- **HR**: Staff management, payroll processing

## 💻 Technical Features

### 🎨 Modern UI/UX
- Glassmorphism design with Waldorf UI Framework v3.2
- Responsive layouts for all devices
- Dark/light theme support
- Interactive dashboards
- Real-time notifications
- Modern animations and transitions

### 🔒 Security
- Role-based access control
- Secure authentication
- Session management with Redis
- Data encryption
- Audit logging
- CSRF protection
- Rate limiting

## 🛠️ Development

### Environment Modes

1. **Development Mode** (`start_dev.bat/sh`):
- Debug mode enabled
- Auto-reload on code changes
- Full error reporting
- Interactive debugger
- Access on all interfaces
- SQLite database

2. **Production Mode** (`start_prod.bat/sh`):
- Gunicorn WSGI server
- Production optimizations
- Error logging
- Security enhancements
- Performance tuning
- PostgreSQL database
- Redis session store

3. **Test Mode** (`start_test.bat/sh`):
- Runs test suite
- Coverage reports
- Performance tests
- Security checks
- Isolated test database

### Access Points
- Local: `http://127.0.0.1:5000`
- Network: `http://192.168.100.4:5000`
- All interfaces: `0.0.0.0:5000`

### Key URLs
- Student Dashboard: `/student_dashboard`
- Course Enrollment: `/course_enrollment`
- Academic Reports: `/student/reports`
- Faculty Portal: `/faculty_dashboard`
- Admin Panel: `/admin`

## 📦 Dependencies

Core dependencies (see `requirements.txt` for full list):
- Flask 2.3.3
- Flask-SQLAlchemy 3.1.1
- Flask-Login 0.6.2
- Gunicorn 21.2.0
- SQLAlchemy 2.0.20
- Werkzeug 2.3.7
- Redis 5.0.0
- Celery 5.3.4

## 🔄 Latest Updates

### Version 3.2.0
- Added production deployment configurations with Gunicorn
- Enhanced security with Redis session management
- Implemented Celery for background tasks
- Updated UI with Waldorf UI Framework v3.2
- Added comprehensive deployment documentation
- Improved development and production startup scripts
- Enhanced error handling and logging
- Added database backup functionality

## 📄 Documentation

- [Deployment Guide](DEPLOYMENT.md) - Comprehensive deployment instructions
- [API Documentation](API.md) - API endpoints and usage
- [Security Guidelines](SECURITY.md) - Security best practices
- [Contributing Guidelines](CONTRIBUTING.md) - How to contribute

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Create a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👥 Support

For support:
- Technical issues: tech@waldorfuniversity.edu
- Security concerns: security@waldorfuniversity.edu
- Emergency support: +1 (555) 123-4567 