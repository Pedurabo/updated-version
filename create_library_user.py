#!/usr/bin/env python3
"""
Script to create a library user account for testing the library management system
"""

import sys
import os
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from app import app
from database import db
from models.user import User
from datetime import datetime

def create_library_user():
    with app.app_context():
        # Check if library user already exists
        library_user = User.query.filter_by(username='library').first()
        
        if library_user:
            print("Library user already exists!")
            print(f"Username: library")
            print(f"Password: library123")
            print(f"Email: library@waldorf.edu")
            return
        
        # Create library user
        library_user = User(
            username='library',
            email='library@waldorf.edu',
            user_type='library',
            first_name='Library',
            last_name='Manager',
            is_active=True
        )
        library_user.set_password('library123')
        
        db.session.add(library_user)
        db.session.commit()
        
        print("✅ Library user created successfully!")
        print("📋 Login Credentials:")
        print("   Username: library")
        print("   Password: library123")
        print("   Email: library@waldorf.edu")
        print("\n🔗 Access Library Dashboard:")
        print("   http://127.0.0.1:5000/library/dashboard")

if __name__ == '__main__':
    create_library_user() 