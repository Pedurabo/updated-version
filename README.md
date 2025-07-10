# Waldorf Colleges and Universities Management System

A comprehensive web-based management system for educational institutions with multi-tenant support, advanced analytics, and modern features.

## Features

### Single Sign-On (SSO) Integration
- Google OAuth2 authentication
- Secure session management
- Role-based access control
- Protected routes with login_required decorator

### Advanced Analytics and Machine Learning
- Student performance prediction
- Dropout risk analysis
- Course success rate prediction
- Data-driven insights generation
- Real-time analytics dashboard

### Multi-Institution Support
- Multi-tenant architecture
- Institution-specific configurations
- Isolated database per institution
- Custom domain support
- Theme customization

### API Documentation
- OpenAPI 3.0 specification
- Interactive Swagger UI
- Comprehensive endpoint documentation
- Request/response schemas
- Authentication documentation

### Core Functionality
- Student management
- Faculty management
- Course management
- Library management
- Finance management
- Administrative tools

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/waldorf-universities.git
cd waldorf-universities
```

2. Create and activate a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
# Create .env file
GOOGLE_CLIENT_ID=your_client_id
GOOGLE_CLIENT_SECRET=your_client_secret
WALDORF_MAIN_DB_URI=your_main_db_uri
WALDORF_ONLINE_DB_URI=your_online_db_uri
SECRET_KEY=your_secret_key
```

## Running the Application

### Development
```bash
python app.py
# or
./start_dev.bat  # Windows
./start_dev.sh   # Linux/Mac
```

### Production
```bash
./start_prod.bat  # Windows
./start_prod.sh   # Linux/Mac
```

### Testing
```bash
./start_test.bat  # Windows
./start_test.sh   # Linux/Mac
```

## Project Structure

```
waldorf-universities/
├── analytics/           # Machine learning and analytics
├── api/                # API documentation
├── auth/               # Authentication and SSO
├── institutions/       # Multi-tenant support
├── models/            # ML models
├── static/            # Static files
├── templates/         # HTML templates
├── tests/             # Test files
└── venv/              # Virtual environment
```

## API Endpoints

### Students
- GET /api/students - List all students
- POST /api/students - Create new student
- GET /api/students/{id} - Get student details

### Courses
- GET /api/courses - List all courses
- POST /api/courses - Create new course
- GET /api/courses/{id} - Get course details

### Faculty
- GET /api/faculty - List all faculty
- POST /api/faculty - Create new faculty member
- GET /api/faculty/{id} - Get faculty details

### Analytics
- GET /api/analytics/student-performance - Get student performance
- GET /api/analytics/course-performance - Get course performance
- GET /api/analytics/department-performance - Get department performance

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- Flask framework
- SQLAlchemy
- scikit-learn
- Google OAuth2
- Swagger UI 