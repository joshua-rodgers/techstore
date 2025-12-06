#!/usr/bin/env python3
"""
TechMart Database Reset Script
Drops all tables and recreates them with fresh sample data
"""

from app import app, db
from database import populate_database
import os

if __name__ == '__main__':
    with app.app_context():
        print("=" * 60)
        print("WARNING: This will delete all data in the database!")
        print("=" * 60)

        response = input("\nAre you sure you want to continue? (yes/no): ")

        if response.lower() != 'yes':
            print("Database reset cancelled.")
            exit(0)

        print("\nResetting database...")
        print("-" * 60)

        # Drop all tables
        db.drop_all()
        print("✓ All tables dropped")

        # Recreate tables
        db.create_all()
        print("✓ Tables recreated")

        # Populate with fresh data
        populate_database()
        print("✓ Database populated with sample data")

        print("-" * 60)
        print("Database reset complete!")
        print("\nThe database has been reset to its initial state.")
