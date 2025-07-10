#!/bin/bash
echo "Starting Waldorf University Management System in production mode..."

# Activate virtual environment if it exists
if [ -f "venv/bin/activate" ]; then
    source venv/bin/activate
else
    echo "Virtual environment not found. Creating one..."
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
fi

# Set environment variables
export FLASK_APP=app.py
export FLASK_ENV=production
export FLASK_DEBUG=0

# Initialize database if it doesn't exist
if [ ! -f "waldorf_university.db" ]; then
    echo "Initializing database..."
    python init_database.py
fi

# Start the application using Gunicorn
echo "Starting Gunicorn production server..."
gunicorn -c gunicorn_config.py wsgi:app 