# TechMart Electronics Store - SQL Injection Training Lab

A deliberately vulnerable web application designed for teaching SQL injection vulnerabilities in a controlled, educational environment.

## ⚠️ WARNING

**This application contains INTENTIONAL security vulnerabilities for educational purposes only.**

- **DO NOT** deploy this application to production environments
- **DO NOT** expose this application to the internet
- **ONLY** run in isolated, controlled VM environments
- **INTENDED** for cybersecurity education and training

## 🎯 Purpose

This lab provides hands-on experience with SQL injection vulnerabilities at progressive difficulty levels:

1. **Level 1 (Beginner)**: Error-based SQL injection
2. **Level 2 (Intermediate)**: UNION-based SQL injection
3. **Level 3 (Advanced)**: Blind boolean-based SQL injection
4. **Level 4 (Expert)**: Time-based blind SQL injection
5. **Level 5 (Expert)**: Second-order SQL injection

## 📋 Prerequisites

- Python 3.10 or higher
- SQLite3
- Basic understanding of SQL and web applications
- Familiarity with HTTP requests and responses

## 🚀 Quick Start

### Option 1: Automated Setup (Recommended)

```bash
# Make setup script executable
chmod +x setup_lab.sh

# Run setup script
./setup_lab.sh

# Activate virtual environment
source venv/bin/activate

# Start the application
python app.py
```

### Option 2: Manual Setup

```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Initialize database
python init_db.py

# Start application
python app.py
```

The application will be available at: **http://localhost:5000**

## 🔑 Test Credentials

| Role     | Username        | Password       |
|----------|-----------------|----------------|
| Admin    | admin           | Admin123!      |
| Employee | sarah_employee  | Employee2024   |
| Customer | customer1       | password123    |

## 🎓 Vulnerable Endpoints

### Level 1: Error-Based SQL Injection
- **Endpoint**: `/search?q=<query>`
- **Method**: GET
- **Difficulty**: Beginner
- **Description**: Direct string concatenation in search functionality with error messages exposed

**Example Payloads**:
```
/search?q='
/search?q=' OR '1'='1
/search?q=' UNION SELECT 1,2,3,4,5,6,7--
```

### Level 2: UNION-Based SQL Injection
- **Endpoint**: `/products/filter?sort=<value>&brand=<value>`
- **Method**: GET
- **Difficulty**: Intermediate
- **Description**: Vulnerable sorting parameter allows UNION-based data extraction

**Example Payloads**:
```
/products/filter?sort=price
/products/filter?sort=name UNION SELECT 1,2,3,4,5,6--
```

### Level 3: Blind Boolean-Based SQL Injection
- **Endpoint**: `/product/info?id=<value>`
- **Method**: GET
- **Difficulty**: Advanced
- **Description**: No error messages, but different responses based on true/false conditions

**Example Payloads**:
```
/product/info?id=1
/product/info?id=1 AND 1=1
/product/info?id=1 AND 1=2
/product/info?id=1 AND (SELECT COUNT(*) FROM user) > 0
```

### Level 4: Time-Based Blind SQL Injection
- **Endpoint**: `/reviews/search?rating=<value>`
- **Method**: GET
- **Difficulty**: Expert
- **Description**: No visible differences, requires timing analysis

**Example Payloads**:
```
/reviews/search?rating=5
/reviews/search?rating=5 AND (SELECT COUNT(*) FROM sqlite_master)
```

### Level 5: Second-Order SQL Injection
- **Endpoints**: `/profile/update` (POST) → `/admin/user-report` (GET)
- **Method**: POST then GET
- **Difficulty**: Expert
- **Description**: Malicious data stored, executed later in different context

**Attack Steps**:
1. Login as customer
2. Update profile email with SQL payload
3. Admin views user report (payload executes)

## 🛠️ Tools for Testing

Recommended tools for practicing SQL injection:

- **sqlmap**: Automated SQL injection tool
  ```bash
  sqlmap -u "http://localhost:5000/search?q=test" --batch
  ```

- **Burp Suite**: Web application security testing
- **Manual testing**: Browser + curl/wget
- **Python requests**: Custom scripts

## 📚 Learning Path

### Beginner Students
1. Start with Level 1 (Error-based)
2. Learn to identify injection points
3. Practice UNION SELECT attacks
4. Extract database schema and data

### Intermediate Students
1. Progress to Level 2 (UNION-based)
2. Learn to bypass basic filters
3. Practice extracting data from multiple tables
4. Learn about different SQL injection types

### Advanced Students
1. Tackle Level 3 (Blind boolean-based)
2. Learn blind injection techniques
3. Practice bit-by-bit data extraction
4. Understand boolean logic in SQL

### Expert Students
1. Master Level 4 (Time-based blind)
2. Practice timing attacks
3. Attempt Level 5 (Second-order)
4. Learn about complex attack chains

## 🧪 Testing Vulnerabilities

Run the automated test script:

```bash
python test_vulnerabilities.py
```

This will test all vulnerable endpoints and confirm they work as intended.

## 🔄 Resetting the Database

If the database becomes corrupted or you want to start fresh:

```bash
python reset_db.py
```

## 📁 Project Structure

```
techmart/
├── app.py                      # Main Flask application
├── database.py                 # Database models and population
├── config.py                   # Configuration modes
├── init_db.py                  # Database initialization script
├── reset_db.py                 # Database reset script
├── test_vulnerabilities.py     # Vulnerability test suite
├── setup_lab.sh               # Automated setup script
├── requirements.txt            # Python dependencies
├── static/
│   ├── css/
│   │   └── style.css          # Styling
│   ├── js/
│   │   └── main.js            # JavaScript
│   └── images/                # Images (placeholder)
└── templates/
    ├── base.html              # Base template
    ├── index.html             # Homepage
    ├── products.html          # Product listing
    ├── search_results.html    # Search results
    ├── product_detail.html    # Product details
    ├── login.html             # Login page
    ├── profile.html           # User profile
    ├── product_exists.html    # Blind SQLi response
    ├── product_not_found.html # Blind SQLi response
    ├── reviews.html           # Reviews listing
    ├── 404.html               # Error page
    └── admin/
        ├── dashboard.html     # Admin dashboard
        └── user_report.html   # User report (second-order)
```

## 🎯 Learning Objectives

By completing this lab, students will learn:

1. **Identification**: How to identify SQL injection vulnerabilities
2. **Exploitation**: Various SQL injection techniques and attack vectors
3. **Tools**: How to use security testing tools (sqlmap, Burp Suite)
4. **Prevention**: Understanding how to prevent SQL injection
5. **Defense**: Secure coding practices and parameterized queries

## 🛡️ Secure vs Vulnerable Code

### Vulnerable Code (Educational - DO NOT USE):
```python
query = f"SELECT * FROM product WHERE name LIKE '%{search_term}%'"
result = db.session.execute(db.text(query))
```

### Secure Code (Production - USE THIS):
```python
query = Product.query.filter(Product.name.like(f'%{search_term}%'))
products = query.all()
```

## 📝 Assignment Ideas

1. **Basic**: Find and exploit the error-based SQL injection
2. **Intermediate**: Extract all usernames and emails from the database
3. **Advanced**: Use blind boolean injection to extract admin password hash
4. **Expert**: Chain multiple vulnerabilities together
5. **Challenge**: Write a Python script to automate data extraction

## 🔍 Defensive Measures

Students should also learn about prevention:

1. **Parameterized Queries**: Use ORM or prepared statements
2. **Input Validation**: Whitelist allowed values
3. **Least Privilege**: Database user permissions
4. **Error Handling**: Don't expose detailed errors
5. **Web Application Firewall**: Detection and blocking

## 📖 Additional Resources

- [OWASP SQL Injection](https://owasp.org/www-community/attacks/SQL_Injection)
- [PortSwigger SQL Injection](https://portswigger.net/web-security/sql-injection)
- [SQLMap Documentation](https://github.com/sqlmapproject/sqlmap/wiki)
- [SQL Injection Cheat Sheet](https://portswigger.net/web-security/sql-injection/cheat-sheet)

## 🤝 Contributing

This is an educational project. If you find issues or have improvements:

1. Ensure changes maintain educational value
2. Test all vulnerabilities still work
3. Update documentation
4. Submit clear pull requests

## 📄 License

This project is for educational purposes only. Use responsibly and ethically.

## 🙏 Acknowledgments

Built following the OWASP Testing Guide and industry best practices for security training.

---

**Remember**: This application is intentionally vulnerable. Never use this code in production environments!
