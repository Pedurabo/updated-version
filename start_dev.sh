#!/bin/bash
echo "Starting Waldorf University Management System in development mode..."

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
export FLASK_ENV=development
export FLASK_DEBUG=1

# Initialize database if it doesn't exist
if [ ! -f "waldorf_university.db" ]; then
    echo "Initializing database..."
    python init_database.py
fi

# Start the application
echo "Starting Flask development server..."
python run.py run --env development --host 0.0.0.0 --port 5000 