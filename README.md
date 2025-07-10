# Waldorf Colleges and Universities Management System

A comprehensive university management system with modern UI and integrated functionality across all departments.

## 🎓 System Overview

The Waldorf Colleges and Universities Management System is a full-featured academic management platform that seamlessly integrates student services, faculty management, administrative functions, and institutional operations.

## 🚀 Quick Start

1. **Run the Application**:
```bash
.\run.bat
```
The server will start at `http://localhost:5000`

2. **Login Credentials**:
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
- Glassmorphism design
- Responsive layouts
- Dark/light theme support
- Interactive dashboards
- Real-time notifications

### 🔒 Security
- Role-based access control
- Secure authentication
- Session management
- Data encryption
- Audit logging

## 🛠️ Development

### Running the Application

1. **Development Mode**:
```bash
.\start_dev.bat
```
Features:
- Debug mode enabled
- Auto-reload active
- Full error reporting
- Interactive debugger
- Access on all interfaces

2. **Production Mode**:
```bash
.\start_prod.bat
```
Features:
- Production optimizations
- Error logging
- Security enhancements
- Performance tuning

3. **Test Mode**:
```bash
.\start_test.bat
```
Features:
- Runs test suite
- Coverage reports
- Performance tests
- Security checks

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

- Flask 2.3.3
- SQLAlchemy 2.0.20
- Werkzeug 2.3.7
- Additional requirements in `requirements.txt`

## 🔄 Updates

### Latest Changes
- Added modern course enrollment portal
- Implemented comprehensive academic reports
- Enhanced transcript functionality
- Added real-time enrollment status
- Improved UI with glassmorphism design
- Added production deployment configurations
- Enhanced security features

## 📄 Documentation

- [Deployment Guide](DEPLOYMENT.md)
- [API Documentation](API.md)
- [Security Guidelines](SECURITY.md)
- [Contributing Guidelines](CONTRIBUTING.md)

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👥 Support

For support:
- Technical issues: tech@waldorfuniversity.edu
- Security concerns: security@waldorfuniversity.edu
- Emergency support: +1 (555) 123-4567 