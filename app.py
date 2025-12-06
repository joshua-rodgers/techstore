from flask import Flask, render_template, request, redirect, url_for, session
from database import db, User, Category, Product, Order, Review
from werkzeug.security import check_password_hash
import os

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///techmart.db'
app.config['SECRET_KEY'] = 'training-key-change-in-production'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)


# ==================== HOMEPAGE ====================
@app.route('/')
def index():
    categories = Category.query.all()
    featured_products = Product.query.limit(8).all()
    return render_template('index.html',
                         categories=categories,
                         products=featured_products)


# ==================== SECURE ROUTES (Phase 2) ====================

@app.route('/products')
def all_products():
    """Secure implementation using SQLAlchemy ORM"""
    category_slug = request.args.get('category', '')
    sort_by = request.args.get('sort', 'name')
    min_price = request.args.get('min_price', 0, type=float)
    max_price = request.args.get('max_price', 10000, type=float)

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


@app.route('/product/<int:product_id>')
def product_detail(product_id):
    """Secure product detail view"""
    product = Product.query.get_or_404(product_id)
    reviews = Review.query.filter_by(product_id=product_id).all()

    return render_template('product_detail.html',
                         product=product,
                         reviews=reviews)


# ==================== VULNERABLE ROUTES (Phase 3) ====================

@app.route('/search')
def search_products():
    """VULNERABLE: Level 1 - Error-Based SQL Injection (Search)

    Difficulty: Beginner
    Detection: Easy (error messages visible)
    Location: Search functionality

    Students should:
    1. Discover error by entering ' in search
    2. Identify injection point
    3. Determine number of columns with UNION
    4. Extract table names
    5. Extract user credentials
    """
    search_term = request.args.get('q', '')
    category_filter = request.args.get('category', '')

    # VULNERABLE: Basic blacklist (students must bypass)
    blocked_keywords = ['DROP', 'DELETE', 'UPDATE', 'INSERT']
    if any(keyword in search_term.upper() for keyword in blocked_keywords):
        return "Invalid search term detected", 400

    try:
        # VULNERABLE QUERY - Direct string concatenation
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
            return f"An error occurred: {error_msg}", 500


@app.route('/products/filter')
def filter_products():
    """VULNERABLE: Level 2 - UNION-Based Injection (Product Filter)

    Difficulty: Intermediate
    Detection: Moderate (no errors, but results change)
    Location: Product sorting/filtering

    Exploitation Path:
    1. Test ?sort=price (normal)
    2. Test ?sort=price DESC; -- (modified order)
    3. Use UNION to inject additional SELECT
    4. Extract data from other tables
    """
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


@app.route('/product/info')
def product_info():
    """VULNERABLE: Level 3 - Blind Boolean-Based (Product Details)

    Difficulty: Advanced
    Detection: Hard (no errors, no visible data change)
    Location: Product ID lookup

    Exploitation Path:
    1. Normal: ?id=1 returns "exists"
    2. Test: ?id=1 AND 1=1 returns "exists"
    3. Test: ?id=1 AND 1=2 returns "not found"
    4. Extract data one bit at a time using boolean conditions
    5. Requires scripting or sqlmap
    """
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
            return render_template('product_exists.html', product_id=product_id)
        else:
            # Product doesn't exist
            return render_template('product_not_found.html')

    except:
        return "Error", 500


@app.route('/reviews/search')
def search_reviews():
    """VULNERABLE: Level 4 - Time-Based Blind (Review System)

    Difficulty: Expert
    Detection: Very hard (timing-based only)
    Location: Review filtering

    Exploitation Path:
    1. Normal query completes instantly
    2. Inject: ?rating=5 AND (SELECT COUNT(*) FROM sqlite_master) (SQLite)
    3. Extract data using SUBSTRING and timing
    4. Requires automation (sqlmap recommended)
    """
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


@app.route('/profile/update', methods=['POST'])
def update_profile():
    """VULNERABLE: Level 5 - Second-Order Injection (Advanced)

    Difficulty: Expert
    Detection: Very hard (payload stored, executed later)
    Location: User profile update

    Note: The payload is stored here but executed in /admin/user-report
    """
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


@app.route('/profile')
def profile():
    """User profile page"""
    if 'user_id' not in session:
        return redirect(url_for('login'))

    user = User.query.get(session['user_id'])
    return render_template('profile.html', user=user)


# ==================== AUTHENTICATION ====================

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


# ==================== ADMIN ROUTES ====================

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
    total_users = User.query.count()
    recent_orders = Order.query.order_by(Order.order_date.desc()).limit(10).all()

    return render_template('admin/dashboard.html',
                         total_products=total_products,
                         total_orders=total_orders,
                         total_users=total_users,
                         recent_orders=recent_orders)


@app.route('/admin/user-report')
def generate_user_report():
    """VULNERABLE: Second-order injection executes here

    This is where the malicious email stored in /profile/update gets executed
    """
    if 'user_id' not in session:
        return redirect(url_for('login'))

    if session.get('role') not in ['employee', 'admin']:
        return "Access denied", 403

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


# ==================== ERROR HANDLERS ====================

@app.errorhandler(404)
def not_found(e):
    return render_template('404.html'), 404


# ==================== MAIN ====================

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        print("Database tables created!")
        print("\n" + "="*60)
        print("TechMart SQL Injection Training Lab")
        print("="*60)
        print("\nVulnerable Endpoints:")
        print("  1. /search - Error-Based SQLi (Beginner)")
        print("  2. /products/filter - UNION-Based SQLi (Intermediate)")
        print("  3. /product/info - Blind Boolean SQLi (Advanced)")
        print("  4. /reviews/search - Time-Based Blind SQLi (Expert)")
        print("  5. /profile/update + /admin/user-report - Second-Order SQLi (Expert)")
        print("\nCredentials:")
        print("  Admin: admin / Admin123!")
        print("  Employee: sarah_employee / Employee2024")
        print("  Customer: customer1 / password123")
        print("\n" + "="*60)
        print("Starting server on http://0.0.0.0:5000")
        print("="*60 + "\n")

    app.run(debug=True, host='0.0.0.0', port=5000)
