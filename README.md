# Waldorf Colleges and Universities Management System

A comprehensive university management system with modern UI, integrated functionality across all departments, and advanced features for academic administration.

## 🎓 System Overview

The Waldorf Colleges and Universities Management System is a full-featured academic management platform that seamlessly integrates student services, faculty management, administrative functions, and institutional operations. Built with modern technologies and best practices for educational institutions.

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- PostgreSQL (for production)
- Redis (for session management and caching)
- Node.js (for mobile app development)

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

4. **Configure environment**:
Create `.env` file with:
```env
FLASK_APP=app.py
FLASK_ENV=development
DB_MODE=sqlite  # or postgresql
DB_HOST=localhost
DB_PORT=5432
DB_NAME=waldorf_db
DB_USER=postgres
DB_PASSWORD=your_password
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USERNAME=your_email
MAIL_PASSWORD=your_password
```

5. **Initialize database**:
```bash
python init_database.py
```

### Running the Application

1. **Development Mode**:
```bash
.\start_dev.bat  # Windows
./start_dev.sh   # Unix/MacOS
```

2. **Production Mode**:
```bash
.\start_prod.bat  # Windows
./start_prod.sh   # Unix/MacOS
```

3. **Default Credentials**:
- Student: `alice123/student123`
- Faculty: `prof001/faculty123`
- Admin: `admin001/admin123`
- HR: `HR001/human123`
- Research: `RD001/research123`

## 🌟 Core Features

### 👨‍🎓 Student Portal
- Course Management
  - Real-time enrollment
  - Interactive course catalog
  - Prerequisites verification
  - Credit tracking
  - Schedule planning

- Academic Records
  - Grade reports
  - Transcript generation
  - Attendance tracking
  - Degree progress
  - Academic standing

- Financial Management
  - Tuition payments
  - Financial aid
  - Scholarships
  - Payment plans
  - Transaction history

### 👨‍🏫 Faculty Portal
- Course Administration
  - Grade submission
  - Attendance tracking
  - Course materials
  - Performance analytics
  - Office hours

### 📊 Administrative Departments
- Admissions
- Registrar
- Finance
- Library
- Campus Services
- HR Management
- Research & Development

## 🔥 Latest Features (v3.2)

### 🗄️ PostgreSQL Integration
- Seamless database migration
- Multi-database support
- Data integrity checks
- Automated backups
- Performance optimization

### 📊 Advanced Reporting Dashboard
- Custom report builder
- Interactive visualizations
- Data analytics
- Export functionality
- Saved templates
- Department-specific metrics

### 📱 Mobile Application
- React Native implementation
- Cross-platform support
- Offline capabilities
- Push notifications
- Biometric authentication
- Real-time updates

### 📧 Email Notification System
- Template-based notifications
- HTML email support
- Bulk notifications
- Scheduled sending
- Event-triggered alerts
- Customizable templates

### 📁 Document Management
- Secure file storage
- Metadata management
- Version control
- Search functionality
- Category organization
- Access control
- Archive support

## 💻 Technical Features

### 🎨 Modern UI/UX
- Glassmorphism design with Waldorf UI Framework v3.2
- Responsive layouts
- Dark/light theme
- Interactive dashboards
- Real-time notifications
- Modern animations

### 🔒 Security
- Role-based access
- Session management with Redis
- Data encryption
- Audit logging
- CSRF protection
- Rate limiting

## 🛠️ Development

### Environment Modes

1. **Development** (`start_dev.bat/sh`):
- Debug mode
- Auto-reload
- SQLite database
- Full error reporting
- Local mail server

2. **Production** (`start_prod.bat/sh`):
- Gunicorn WSGI server
- PostgreSQL database
- Redis caching
- Error logging
- Mail server integration

3. **Test** (`start_test.bat/sh`):
- Automated testing
- Coverage reports
- Performance tests
- Security checks

## 📦 Dependencies

Core dependencies (see `requirements.txt` for full list):
- Flask 2.3.3
- SQLAlchemy 2.0.20
- PostgreSQL 2.9.7
- Redis 5.0.0
- Celery 5.3.4
- React Native
- Additional processing libraries

## 🔄 Updates & Maintenance

### Latest Changes (v3.2.0)
- Added PostgreSQL migration support
- Implemented advanced reporting dashboard
- Added React Native mobile application
- Enhanced email notification system
- Added document management system
- Improved UI with Waldorf Framework v3.2

### Upcoming Features (v3.3.0)
- AI-powered analytics
- Blockchain certificates
- Virtual classroom integration
- Advanced research tools
- Mobile app enhancements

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