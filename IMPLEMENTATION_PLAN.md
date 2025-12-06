# TechMart Electronics Store - SQL Injection Training Lab
## Phased Implementation Plan

---

## Design Theme
**Visual Inspiration**: Modern electronics e-commerce platform with clean, professional aesthetic
- Primary color: Green (#3BB77E)
- Clean white backgrounds
- Modern sans-serif typography
- Product grid layouts
- Category-based navigation
- Search-first interface

---

## PHASE 1: Foundation & Basic Infrastructure
**Goal**: Create secure base application with database and core routing

### 1.1 Project Setup
```bash
# Directory structure
techmart/
├── app.py
├── database.py
├── requirements.txt
├── static/
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── main.js
│   └── images/
└── templates/
    ├── base.html
    ├── index.html
    ├── products.html
    ├── product_detail.html
    ├── login.html
    └── admin/
        └── dashboard.html
```

### 1.2 Dependencies (requirements.txt)
```
Flask==3.0.0
Flask-SQLAlchemy==3.1.1
Werkzeug==3.0.1
```

### 1.3 Database Schema (database.py)
```python
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash
from datetime import datetime

db = SQLAlchemy()

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(200), nullable=False)
    role = db.Column(db.String(20), default='customer')  # customer, employee, admin
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Category(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    slug = db.Column(db.String(50), unique=True)
    icon = db.Column(db.String(50))

class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    price = db.Column(db.Float, nullable=False)
    stock = db.Column(db.Integer, default=0)
    category_id = db.Column(db.Integer, db.ForeignKey('category.id'))
    image_url = db.Column(db.String(200))
    brand = db.Column(db.String(50))
    rating = db.Column(db.Float, default=0.0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
class Order(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    product_id = db.Column(db.Integer, db.ForeignKey('product.id'))
    quantity = db.Column(db.Integer, nullable=False)
    total_price = db.Column(db.Float, nullable=False)
    order_date = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(20), default='pending')

class Review(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    product_id = db.Column(db.Integer, db.ForeignKey('product.id'))
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    rating = db.Column(db.Integer, nullable=False)
    comment = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
```

### 1.4 Sample Data Population
```python
def populate_database():
    """Populate with realistic electronics store data"""
    
    # Categories
    categories = [
        {'name': 'Laptops', 'slug': 'laptops', 'icon': '💻'},
        {'name': 'Smartphones', 'slug': 'smartphones', 'icon': '📱'},
        {'name': 'Tablets', 'slug': 'tablets', 'icon': '📱'},
        {'name': 'Audio', 'slug': 'audio', 'icon': '🎧'},
        {'name': 'Accessories', 'slug': 'accessories', 'icon': '⌨️'},
        {'name': 'Gaming', 'slug': 'gaming', 'icon': '🎮'},
    ]
    
    # Users (including employees and admin)
    users = [
        {'username': 'admin', 'email': 'admin@techmart.com', 
         'password': 'Admin123!', 'role': 'admin'},
        {'username': 'sarah_employee', 'email': 'sarah@techmart.com', 
         'password': 'Employee2024', 'role': 'employee'},
        {'username': 'mike_employee', 'email': 'mike@techmart.com', 
         'password': 'Mike@Tech24', 'role': 'employee'},
        {'username': 'customer1', 'email': 'john@email.com', 
         'password': 'password123', 'role': 'customer'},
    ]
    
    # Products (50+ items for realism)
    products = [
        {'name': 'MacBook Pro 16"', 'price': 2499.99, 'category': 'Laptops', 
         'brand': 'Apple', 'stock': 25, 'rating': 4.8},
        {'name': 'Dell XPS 15', 'price': 1899.99, 'category': 'Laptops',
         'brand': 'Dell', 'stock': 30, 'rating': 4.6},
        {'name': 'iPhone 15 Pro', 'price': 999.99, 'category': 'Smartphones',
         'brand': 'Apple', 'stock': 50, 'rating': 4.7},
        # ... more products
    ]
```

### 1.5 Basic Flask App (app.py)
```python
from flask import Flask, render_template, request, redirect, url_for
from database import db, User, Category, Product, Order, Review
import os

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///techmart.db'
app.config['SECRET_KEY'] = 'your-secret-key-here'

db.init_app(app)

@app.route('/')
def index():
    categories = Category.query.all()
    featured_products = Product.query.limit(8).all()
    return render_template('index.html', 
                         categories=categories, 
                         products=featured_products)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        # populate_database()  # Run once
    app.run(debug=True, host='0.0.0.0', port=5000)
```

### 1.6 Base Template (templates/base.html)
```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{% block title %}TechMart - Electronics & Technology Store{% endblock %}</title>
    <link rel="stylesheet" href="{{ url_for('static', filename='css/style.css') }}">
</head>
<body>
    <header>
        <div class="top-bar">
            <div class="container">
                <span>Tech Deals - Save on the latest electronics</span>
                <div class="top-links">
                    <a href="#">About Us</a>
                    <a href="#">My Account</a>
                    <a href="#">Wishlist</a>
                    <a href="#">Order Tracking</a>
                </div>
            </div>
        </div>
        <nav class="main-nav">
            <div class="container">
                <div class="logo">
                    <h1>💻 TechMart</h1>
                </div>
                <div class="search-bar">
                    <form action="{{ url_for('search_products') }}" method="GET">
                        <input type="text" name="q" placeholder="Search for products...">
                        <button type="submit">Search</button>
                    </form>
                </div>
                <div class="nav-icons">
                    <a href="#">Compare</a>
                    <a href="#">Wishlist</a>
                    <a href="#">Cart (0)</a>
                    <a href="{{ url_for('login') }}">Account</a>
                </div>
            </div>
        </nav>
        <div class="category-nav">
            <div class="container">
                <a href="{{ url_for('index') }}">Home</a>
                <a href="#">About</a>
                <a href="{{ url_for('all_products') }}">Shop</a>
                <a href="#">Vendors</a>
                <a href="#">Blog</a>
                <a href="#">Contact</a>
            </div>
        </div>
    </header>

    <main>
        {% block content %}{% endblock %}
    </main>

    <footer>
        <div class="container">
            <p>&copy; 2024 TechMart. All rights reserved.</p>
        </div>
    </footer>

    <script src="{{ url_for('static', filename='js/main.js') }}"></script>
</body>
</html>
```

**Phase 1 Validation Checklist:**
- [ ] Database creates successfully
- [ ] Sample data loads
- [ ] Homepage renders with categories
- [ ] Navigation works
- [ ] CSS loads properly
- [ ] All routes return 200 status

---

## PHASE 2: Core Features (Secure Implementation)
**Goal**: Build all features SECURELY first - we'll intentionally break them in Phase 3

### 2.1 Product Browsing (SECURE)
```python
@app.route('/products')
def all_products():
    """Secure implementation using SQLAlchemy ORM"""
    category_slug = request.args.get('category', '')
    sort_by = request.args.get('sort', 'name')
    min_price = request.args.get('min_price', 0, type=float)
    max_price = request.args.get('max_price', 1000, type=float)
    
    query = Product.query
    
    if category_slug:
        category = Category.query.filter_by(slug=category_slug).first()
        if category:
            query = query.filter_by(category_id=category.id)
    
    # Secure sorting with whitelist
    allowed_sorts = ['name', 'price', 'rating']
    if sort_by in allowed_sorts:
        query = query.order_by(getattr(Product, sort_by))
    
    query = query.filter(Product.price >= min_price, Product.price <= max_price)
    
    products = query.all()
    categories = Category.query.all()
    
    return render_template('products.html', 
                         products=products, 
                         categories=categories)
```

### 2.2 Search Functionality (SECURE)
```python
@app.route('/search')
def search_products():
    """Secure search using parameterized queries"""
    search_term = request.args.get('q', '')
    category_filter = request.args.get('category', '')
    
    query = Product.query
    
    if search_term:
        # Secure: using SQLAlchemy's like with parameter binding
        query = query.filter(Product.name.like(f'%{search_term}%'))
    
    if category_filter:
        query = query.filter_by(category_id=category_filter)
    
    products = query.all()
    
    return render_template('search_results.html', 
                         products=products, 
                         search_term=search_term)
```

### 2.3 Product Details (SECURE)
```python
@app.route('/product/<int:product_id>')
def product_detail(product_id):
    """Secure product detail view"""
    product = Product.query.get_or_404(product_id)
    reviews = Review.query.filter_by(product_id=product_id).all()
    
    return render_template('product_detail.html', 
                         product=product, 
                         reviews=reviews)
```

### 2.4 User Authentication (SECURE)
```python
from werkzeug.security import check_password_hash
from flask import session

@app.route('/login', methods=['GET', 'POST'])
def login():
    """Secure login implementation"""
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        user = User.query.filter_by(username=username).first()
        
        if user and check_password_hash(user.password_hash, password):
            session['user_id'] = user.id
            session['username'] = user.username
            session['role'] = user.role
            return redirect(url_for('index'))
        else:
            return render_template('login.html', 
                                 error='Invalid credentials')
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))
```

### 2.5 Employee Dashboard (SECURE)
```python
@app.route('/admin/dashboard')
def admin_dashboard():
    """Secure admin dashboard with role check"""
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    if session.get('role') not in ['employee', 'admin']:
        return "Access denied", 403
    
    # Secure data retrieval
    total_products = Product.query.count()
    total_orders = Order.query.count()
    recent_orders = Order.query.order_by(Order.order_date.desc()).limit(10).all()
    
    return render_template('admin/dashboard.html',
                         total_products=total_products,
                         total_orders=total_orders,
                         recent_orders=recent_orders)
```

**Phase 2 Validation Checklist:**
- [ ] All features work correctly
- [ ] No SQL injection vulnerabilities (test with basic payloads)
- [ ] Authentication works
- [ ] Role-based access control works
- [ ] Search returns correct results
- [ ] Sorting/filtering works

---

## PHASE 3: Intentional Vulnerabilities (The Training Component)
**Goal**: Systematically introduce SQL injection vulnerabilities at different skill levels

### 3.1 VULNERABILITY LEVEL 1: Error-Based SQL Injection (Search)

**Location**: Search functionality  
**Difficulty**: Beginner  
**Detection**: Easy (error messages visible)

```python
@app.route('/search')
def search_products_vulnerable():
    """VULNERABLE: Intentional SQL injection for training"""
    search_term = request.args.get('q', '')
    category_filter = request.args.get('category', '')
    
    # VULNERABLE: Direct string concatenation
    # Basic blacklist (students must bypass)
    blocked_keywords = ['DROP', 'DELETE', 'UPDATE', 'INSERT']
    if any(keyword in search_term.upper() for keyword in blocked_keywords):
        return "Invalid search term detected", 400
    
    try:
        # VULNERABLE QUERY
        if category_filter:
            query = f"""
                SELECT p.id, p.name, p.description, p.price, p.stock, 
                       p.brand, p.rating, c.name as category_name
                FROM product p
                JOIN category c ON p.category_id = c.id
                WHERE p.name LIKE '%{search_term}%'
                AND c.id = {category_filter}
                ORDER BY p.rating DESC
            """
        else:
            query = f"""
                SELECT p.id, p.name, p.description, p.price, p.stock, 
                       p.brand, p.rating, c.name as category_name
                FROM product p
                JOIN category c ON p.category_id = c.id
                WHERE p.name LIKE '%{search_term}%'
                ORDER BY p.rating DESC
            """
        
        # Execute raw SQL
        result = db.session.execute(db.text(query))
        products = result.fetchall()
        
        return render_template('search_results.html', 
                             products=products, 
                             search_term=search_term)
    
    except Exception as e:
        # VULNERABILITY: Partial error disclosure
        error_msg = str(e)
        if 'syntax' in error_msg.lower():
            return f"Search error: Invalid syntax in query", 500
        elif 'column' in error_msg.lower():
            return f"Database error: {error_msg[:100]}", 500
        else:
            return "An error occurred", 500
```

**Exploitation Path for Students:**
1. Discover error by entering `'` in search
2. Identify injection point
3. Determine number of columns with UNION
4. Extract table names
5. Extract user credentials

### 3.2 VULNERABILITY LEVEL 2: UNION-Based Injection (Product Filter)

**Location**: Product sorting/filtering  
**Difficulty**: Intermediate  
**Detection**: Moderate (no errors, but results change)

```python
@app.route('/products/filter')
def filter_products_vulnerable():
    """VULNERABLE: UNION-based SQL injection"""
    sort_by = request.args.get('sort', 'name')
    order = request.args.get('order', 'ASC')
    brand = request.args.get('brand', '')
    
    # Minimal sanitization (students must work around)
    if order.upper() not in ['ASC', 'DESC']:
        order = 'ASC'
    
    # VULNERABLE: sort_by parameter
    query = f"""
        SELECT p.id, p.name, p.price, p.brand, p.stock, p.rating
        FROM product p
        WHERE p.brand LIKE '%{brand}%'
        ORDER BY {sort_by} {order}
    """
    
    try:
        result = db.session.execute(db.text(query))
        products = result.fetchall()
        
        return render_template('products.html', products=products)
    
    except:
        # Minimal error info
        return "Error loading products", 500
```

**Exploitation Path:**
1. Test `?sort=price` (normal)
2. Test `?sort=price DESC; --` (modified order)
3. Use UNION to inject additional SELECT
4. Extract data from other tables

### 3.3 VULNERABILITY LEVEL 3: Blind Boolean-Based (Product Details)

**Location**: Product ID lookup  
**Difficulty**: Advanced  
**Detection**: Hard (no errors, no visible data change)

```python
@app.route('/product/info')
def product_info_vulnerable():
    """VULNERABLE: Blind boolean-based SQL injection"""
    product_id = request.args.get('id', '1')
    
    # VULNERABLE: Blind injection in WHERE clause
    query = f"""
        SELECT COUNT(*) as count
        FROM product
        WHERE id = {product_id}
    """
    
    try:
        result = db.session.execute(db.text(query))
        count = result.scalar()
        
        if count > 0:
            # Product exists - show different page
            return render_template('product_exists.html')
        else:
            # Product doesn't exist
            return render_template('product_not_found.html')
    
    except:
        return "Error", 500
```

**Exploitation Path:**
1. Normal: `?id=1` returns "exists"
2. Test: `?id=1 AND 1=1` returns "exists"
3. Test: `?id=1 AND 1=2` returns "not found"
4. Extract data one bit at a time using boolean conditions
5. Requires scripting or sqlmap

### 3.4 VULNERABILITY LEVEL 4: Time-Based Blind (Review System)

**Location**: Review filtering  
**Difficulty**: Expert  
**Detection**: Very hard (timing-based only)

```python
@app.route('/reviews/search')
def search_reviews_vulnerable():
    """VULNERABLE: Time-based blind SQL injection"""
    rating_filter = request.args.get('rating', '5')
    
    # VULNERABLE: Time-based blind injection
    query = f"""
        SELECT r.id, r.comment, r.rating, u.username, p.name as product_name
        FROM review r
        JOIN user u ON r.user_id = u.id
        JOIN product p ON r.product_id = p.id
        WHERE r.rating >= {rating_filter}
        ORDER BY r.created_at DESC
    """
    
    try:
        result = db.session.execute(db.text(query))
        reviews = result.fetchall()
        
        return render_template('reviews.html', reviews=reviews)
    
    except:
        return "Error loading reviews", 500
```

**Exploitation Path:**
1. Normal query completes instantly
2. Inject: `?rating=5 AND SLEEP(5)` (MySQL) or equivalent
3. If response takes 5 seconds, injection works
4. Extract data using SUBSTRING and timing
5. Requires automation (sqlmap recommended)

### 3.5 Second-Order Injection (Advanced)

**Location**: User profile update  
**Difficulty**: Expert  
**Detection**: Very hard (payload stored, executed later)

```python
@app.route('/profile/update', methods=['POST'])
def update_profile_vulnerable():
    """VULNERABLE: Second-order SQL injection"""
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    new_email = request.form.get('email')
    user_id = session['user_id']
    
    # Store the email (could contain SQL)
    update_query = f"""
        UPDATE user
        SET email = '{new_email}'
        WHERE id = {user_id}
    """
    
    db.session.execute(db.text(update_query))
    db.session.commit()
    
    return redirect(url_for('profile'))

@app.route('/admin/user-report')
def generate_user_report():
    """VULNERABLE: Second-order injection executes here"""
    # VULNERABLE: Email field used in query without sanitization
    query = """
        SELECT username, email, created_at
        FROM user
        ORDER BY email
    """
    
    # The malicious email gets executed when report runs
    result = db.session.execute(db.text(query))
    users = result.fetchall()
    
    return render_template('admin/user_report.html', users=users)
```

**Phase 3 Validation Checklist:**
- [ ] Each vulnerability is independently exploitable
- [ ] Vulnerabilities don't interfere with each other
- [ ] Error messages provide appropriate level of info
- [ ] Secure features remain secure
- [ ] Test basic payloads work on each vulnerability

---

## PHASE 4: Student Documentation & Lab Setup

### 4.1 Create Separate Branches
```bash
# Secure version (reference)
git checkout -b secure-version

# Vulnerable version (training)
git checkout -b vulnerable-version
```

### 4.2 Lab Environment Setup Script
```bash
#!/bin/bash
# setup_lab.sh

# Create isolated VM environment
echo "Setting up TechMart SQL Injection Lab..."

# Install dependencies
pip install -r requirements.txt

# Initialize database
python << EOF
from app import app, db
from database import populate_database

with app.app_context():
    db.create_all()
    populate_database()
    print("Database initialized with sample data")
EOF

# Start application
echo "Starting TechMart on http://localhost:5000"
python app.py
```

### 4.3 Configuration for Different Difficulty Modes
```python
# config.py
class Config:
    SQLALCHEMY_DATABASE_URI = 'sqlite:///techmart.db'
    SECRET_KEY = 'training-key-change-in-production'

class BeginnerMode(Config):
    """Level 1: Error-based only"""
    ENABLE_ERROR_MESSAGES = True
    VULNERABLE_ENDPOINTS = ['search']

class IntermediateMode(Config):
    """Levels 1-2: Error-based + UNION"""
    ENABLE_ERROR_MESSAGES = True
    VULNERABLE_ENDPOINTS = ['search', 'filter']

class AdvancedMode(Config):
    """Levels 1-4: All vulnerabilities"""
    ENABLE_ERROR_MESSAGES = False
    VULNERABLE_ENDPOINTS = ['search', 'filter', 'product_info', 'reviews']

class ExpertMode(Config):
    """All vulnerabilities + second-order"""
    ENABLE_ERROR_MESSAGES = False
    VULNERABLE_ENDPOINTS = ['search', 'filter', 'product_info', 'reviews', 'profile']
```

**Phase 4 Deliverables:**
- [ ] Vulnerable version fully tested
- [ ] Secure reference version available
- [ ] Setup scripts work on fresh VM
- [ ] Configuration modes tested
- [ ] Student documentation complete

---

## PHASE 5: Testing & Validation

### 5.1 Automated Testing Script
```python
# test_vulnerabilities.py
import requests

BASE_URL = "http://localhost:5000"

def test_error_based_sqli():
    """Test Level 1: Error-based"""
    payloads = [
        "'",  # Should trigger error
        "' OR '1'='1",  # Should return all products
        "' UNION SELECT NULL--",  # Column count discovery
    ]
    
    for payload in payloads:
        response = requests.get(f"{BASE_URL}/search?q={payload}")
        print(f"Payload: {payload}")
        print(f"Status: {response.status_code}")
        print(f"Response length: {len(response.text)}")
        print("---")

def test_union_based_sqli():
    """Test Level 2: UNION-based"""
    # Test on sort parameter
    payload = "name UNION SELECT 1,2,3,4,5,6--"
    response = requests.get(f"{BASE_URL}/products/filter?sort={payload}")
    print(f"UNION test status: {response.status_code}")

def test_blind_boolean():
    """Test Level 3: Boolean-based blind"""
    true_payload = "1 AND 1=1"
    false_payload = "1 AND 1=2"
    
    response_true = requests.get(f"{BASE_URL}/product/info?id={true_payload}")
    response_false = requests.get(f"{BASE_URL}/product/info?id={false_payload}")
    
    if response_true.text != response_false.text:
        print("Boolean blind injection confirmed!")
    else:
        print("Boolean blind injection NOT working")

if __name__ == "__main__":
    print("Testing SQL Injection Vulnerabilities...")
    test_error_based_sqli()
    test_union_based_sqli()
    test_blind_boolean()
```

### 5.2 Validation Checklist

**Functionality Tests:**
- [ ] Homepage loads correctly
- [ ] Search works with normal queries
- [ ] Product browsing works
- [ ] Login system works
- [ ] Admin dashboard accessible to employees

**Security Tests (Vulnerable Version):**
- [ ] Error-based SQLi exploitable in search
- [ ] UNION-based SQLi exploitable in filter
- [ ] Blind boolean SQLi exploitable in product info
- [ ] Time-based SQLi exploitable in reviews
- [ ] Second-order SQLi exploitable in profile

**Security Tests (Secure Version):**
- [ ] All SQLi payloads properly blocked
- [ ] Error messages don't leak information
- [ ] Parameterized queries used throughout
- [ ] Input validation in place

---

## SUCCESS CRITERIA

### Application Requirements
✅ Professional, modern UI matching grocery store theme  
✅ 50+ products across 6+ categories  
✅ Realistic user accounts (admin, employees, customers)  
✅ Full search and filter functionality  
✅ Authentication and role-based access  

### Vulnerability Requirements
✅ 5 distinct SQL injection types implemented  
✅ Progressive difficulty (beginner → expert)  
✅ Each vulnerability independently exploitable  
✅ Realistic scenarios (not contrived examples)  
✅ Bypass mechanisms for students to learn evasion  

### Educational Requirements
✅ Clear progression path for students  
✅ Vulnerabilities map to real-world scenarios  
✅ Both secure and vulnerable versions available  
✅ Comprehensive exploitation documentation  
✅ Tool usage required (sqlmap, Burp Suite)  

---

## DEPLOYMENT NOTES

### For Isolated VM Environment
```bash
# Recommended: Ubuntu 22.04 LTS
# Install Python 3.10+
sudo apt update
sudo apt install python3.10 python3-pip sqlite3

# Clone repository
git clone <repo-url>
cd techmart

# Setup virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Initialize database
python init_db.py

# Run application
python app.py
```

### Network Isolation
- VM should NOT have internet access
- Internal network only (classroom LAN)
- No outbound connections allowed
- Students access via internal IP

### Monitoring Recommendations
- Log all SQL queries to file
- Monitor for exploitation attempts
- Track student progress through logs
- Review successful exploits for grading

---

## MAINTENANCE & UPDATES

### Adding New Vulnerabilities
1. Create new route in vulnerable version
2. Add to configuration modes
3. Document exploitation technique
4. Add to test suite
5. Update student documentation

### Removing Vulnerabilities
1. Replace vulnerable function with secure version
2. Update configuration
3. Test thoroughly
4. Update documentation

### Database Reset
```python
# reset_db.py
from app import app, db
from database import populate_database

with app.app_context():
    db.drop_all()
    db.create_all()
    populate_database()
    print("Database reset complete")
```

---

## ESTIMATED TIMELINE

- **Phase 1**: 2-3 hours (foundation)
- **Phase 2**: 4-6 hours (secure features)
- **Phase 3**: 3-4 hours (vulnerabilities)
- **Phase 4**: 2-3 hours (documentation)
- **Phase 5**: 2-3 hours (testing)

**Total**: 13-19 hours for complete implementation

---

## NEXT STEPS

1. Review this implementation plan
2. Set up development environment
3. Begin Phase 1 foundation
4. Test each phase before proceeding
5. Create student documentation (next file)
