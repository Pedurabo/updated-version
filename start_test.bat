@echo off
echo Starting Waldorf University Management System in test mode...

:: Set environment variables
set FLASK_APP=app.py
set FLASK_ENV=testing
set FLASK_DEBUG=1
set TESTING=1

:: Run tests
echo Running tests...
python -m pytest tests/ 