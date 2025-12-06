#!/usr/bin/env python3
"""
TechMart Database Initialization Script
This script initializes the database and populates it with sample data
"""

from app import app, db
from database import populate_database

if __name__ == '__main__':
    with app.app_context():
        print("Initializing TechMart database...")
        print("-" * 60)

        # Create all tables
        db.create_all()
        print("✓ Database tables created")

        # Populate with sample data
        populate_database()
        print("✓ Database populated with sample data")

        print("-" * 60)
        print("Database initialization complete!")
        print("\nYou can now run the application with: python app.py")
