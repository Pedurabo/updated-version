#!/usr/bin/env python3
"""
Run script for Waldorf University Management System
"""

import os
import sys

# Add the current directory to Python path
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from app import app

if __name__ == '__main__':
    print("🚀 Starting Waldorf Management System Web Server...")
    print("🌐 Open Chrome and go to: http://localhost:5000")
    print("🛑 Press Ctrl+C to stop the server")
    app.run(debug=True) 