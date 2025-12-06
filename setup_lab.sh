#!/bin/bash
# TechMart SQL Injection Lab Setup Script

set -e  # Exit on error

echo "======================================================================"
echo "TechMart SQL Injection Training Lab - Setup"
echo "======================================================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed"
    echo "Please install Python 3.10 or higher"
    exit 1
fi

echo "✓ Python 3 found: $(python3 --version)"

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo ""
    echo "Creating virtual environment..."
    python3 -m venv venv
    echo "✓ Virtual environment created"
else
    echo "✓ Virtual environment already exists"
fi

# Activate virtual environment
echo ""
echo "Activating virtual environment..."
source venv/bin/activate
echo "✓ Virtual environment activated"

# Install dependencies
echo ""
echo "Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt
echo "✓ Dependencies installed"

# Initialize database
echo ""
echo "Initializing database..."
python3 init_db.py
echo "✓ Database initialized"

echo ""
echo "======================================================================"
echo "Setup Complete!"
echo "======================================================================"
echo ""
echo "To start the application:"
echo "  1. Activate the virtual environment: source venv/bin/activate"
echo "  2. Run the application: python app.py"
echo "  3. Access at: http://localhost:5000"
echo ""
echo "Test credentials:"
echo "  Admin:    admin / Admin123!"
echo "  Employee: sarah_employee / Employee2024"
echo "  Customer: customer1 / password123"
echo ""
echo "To test vulnerabilities:"
echo "  python test_vulnerabilities.py"
echo ""
echo "======================================================================"
