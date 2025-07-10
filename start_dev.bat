@echo off
echo Starting Waldorf University Management System in development mode...

:: Set environment variables
set FLASK_APP=app.py
set FLASK_ENV=development
set FLASK_DEBUG=1

:: Initialize database if it doesn't exist
if not exist waldorf_university.db (
    echo Initializing database...
    python init_database.py
)

:: Start the application
echo Starting Flask development server...
python app.py 