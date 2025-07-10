#!/bin/bash
echo "Starting Waldorf University Management System in test mode..."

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
export FLASK_ENV=testing
export FLASK_DEBUG=1
export TESTING=1

# Run tests
echo "Running tests..."
python run.py test 