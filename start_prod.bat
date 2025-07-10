@echo off
echo Starting Waldorf University Management System in Production Mode...

:: Set environment variables
set FLASK_APP=app.py
set FLASK_ENV=production
set FLASK_DEBUG=0

:: Activate virtual environment if it exists
if exist venv\Scripts\activate.bat (
    call venv\Scripts\activate.bat
) else (
    echo Virtual environment not found. Creating one...
    python -m venv venv
    call venv\Scripts\activate.bat
    pip install -r requirements.txt
)

:: Start Gunicorn with production configuration
echo Starting Gunicorn production server...
gunicorn -c gunicorn_config.py wsgi:app 