#!/usr/bin/env python3
"""
Database module for Waldorf University Management System
"""

from flask_sqlalchemy import SQLAlchemy

# Initialize Flask-SQLAlchemy
db = SQLAlchemy()

def init_app(app):
    """Initialize database with Flask app"""
    db.init_app(app)
    
    # Create tables if they don't exist
    with app.app_context():
        try:
            db.create_all()
            print("✅ Database tables created successfully!")
        except Exception as e:
            print(f"⚠️ Error creating database tables: {e}")
            print("Using fallback in-memory data...") 