@echo off
echo Starting Waldorf University Management System in production mode...

:: Set environment variables
set FLASK_APP=app.py
set FLASK_ENV=production
set FLASK_DEBUG=0

:: Initialize database if it doesn't exist
if not exist waldorf_university.db (
    echo Initializing database...
    python init_database.py
)

:: Start the application
echo Starting production server...
python app.py 