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


def populate_database():
    """Populate with realistic electronics store data"""

    # Clear existing data
    db.session.query(Review).delete()
    db.session.query(Order).delete()
    db.session.query(Product).delete()
    db.session.query(Category).delete()
    db.session.query(User).delete()

    # Categories
    categories_data = [
        {'name': 'Laptops', 'slug': 'laptops', 'icon': '💻'},
        {'name': 'Smartphones', 'slug': 'smartphones', 'icon': '📱'},
        {'name': 'Tablets', 'slug': 'tablets', 'icon': '📱'},
        {'name': 'Audio', 'slug': 'audio', 'icon': '🎧'},
        {'name': 'Accessories', 'slug': 'accessories', 'icon': '⌨️'},
        {'name': 'Gaming', 'slug': 'gaming', 'icon': '🎮'},
    ]

    for cat_data in categories_data:
        category = Category(**cat_data)
        db.session.add(category)

    db.session.commit()

    # Users (including employees and admin)
    users_data = [
        {'username': 'admin', 'email': 'admin@techmart.com',
         'password': 'Admin123!', 'role': 'admin'},
        {'username': 'sarah_employee', 'email': 'sarah@techmart.com',
         'password': 'Employee2024', 'role': 'employee'},
        {'username': 'mike_employee', 'email': 'mike@techmart.com',
         'password': 'Mike@Tech24', 'role': 'employee'},
        {'username': 'customer1', 'email': 'john@email.com',
         'password': 'password123', 'role': 'customer'},
        {'username': 'customer2', 'email': 'jane@email.com',
         'password': 'password123', 'role': 'customer'},
    ]

    for user_data in users_data:
        password = user_data.pop('password')
        user = User(**user_data)
        user.password_hash = generate_password_hash(password)
        db.session.add(user)

    db.session.commit()

    # Products (50+ items for realism)
    laptops_cat = Category.query.filter_by(slug='laptops').first()
    smartphones_cat = Category.query.filter_by(slug='smartphones').first()
    tablets_cat = Category.query.filter_by(slug='tablets').first()
    audio_cat = Category.query.filter_by(slug='audio').first()
    accessories_cat = Category.query.filter_by(slug='accessories').first()
    gaming_cat = Category.query.filter_by(slug='gaming').first()

    products_data = [
        # Laptops
        {'name': 'MacBook Pro 16"', 'price': 2499.99, 'category_id': laptops_cat.id,
         'brand': 'Apple', 'stock': 25, 'rating': 4.8,
         'description': 'Powerful laptop with M3 Pro chip, 16-inch Liquid Retina XDR display'},
        {'name': 'Dell XPS 15', 'price': 1899.99, 'category_id': laptops_cat.id,
         'brand': 'Dell', 'stock': 30, 'rating': 4.6,
         'description': 'Premium laptop with 12th Gen Intel Core i7, NVIDIA GeForce RTX 3050'},
        {'name': 'HP Spectre x360', 'price': 1599.99, 'category_id': laptops_cat.id,
         'brand': 'HP', 'stock': 20, 'rating': 4.5,
         'description': 'Convertible 2-in-1 laptop with 13.5-inch OLED display'},
        {'name': 'Lenovo ThinkPad X1 Carbon', 'price': 1749.99, 'category_id': laptops_cat.id,
         'brand': 'Lenovo', 'stock': 15, 'rating': 4.7,
         'description': 'Business laptop with 14-inch display, Intel Core i7'},
        {'name': 'ASUS ROG Zephyrus G14', 'price': 1999.99, 'category_id': laptops_cat.id,
         'brand': 'ASUS', 'stock': 18, 'rating': 4.8,
         'description': 'Gaming laptop with AMD Ryzen 9, NVIDIA RTX 4060'},
        {'name': 'Microsoft Surface Laptop 5', 'price': 1299.99, 'category_id': laptops_cat.id,
         'brand': 'Microsoft', 'stock': 22, 'rating': 4.4,
         'description': '13.5-inch PixelSense touchscreen, Intel Core i5'},
        {'name': 'Acer Swift 3', 'price': 899.99, 'category_id': laptops_cat.id,
         'brand': 'Acer', 'stock': 35, 'rating': 4.2,
         'description': 'Budget-friendly laptop with AMD Ryzen 7'},
        {'name': 'MSI Prestige 14', 'price': 1449.99, 'category_id': laptops_cat.id,
         'brand': 'MSI', 'stock': 12, 'rating': 4.3,
         'description': 'Creator laptop with Intel Core i7, GTX 1650'},

        # Smartphones
        {'name': 'iPhone 15 Pro', 'price': 999.99, 'category_id': smartphones_cat.id,
         'brand': 'Apple', 'stock': 50, 'rating': 4.7,
         'description': 'Latest iPhone with A17 Pro chip, titanium design'},
        {'name': 'iPhone 15', 'price': 799.99, 'category_id': smartphones_cat.id,
         'brand': 'Apple', 'stock': 60, 'rating': 4.6,
         'description': 'iPhone 15 with Dynamic Island, 48MP camera'},
        {'name': 'Samsung Galaxy S24 Ultra', 'price': 1199.99, 'category_id': smartphones_cat.id,
         'brand': 'Samsung', 'stock': 40, 'rating': 4.8,
         'description': 'Premium Android phone with S Pen, 200MP camera'},
        {'name': 'Samsung Galaxy S24', 'price': 899.99, 'category_id': smartphones_cat.id,
         'brand': 'Samsung', 'stock': 45, 'rating': 4.5,
         'description': 'Flagship Galaxy phone with AI features'},
        {'name': 'Google Pixel 8 Pro', 'price': 999.99, 'category_id': smartphones_cat.id,
         'brand': 'Google', 'stock': 35, 'rating': 4.6,
         'description': 'Google phone with best-in-class camera and AI'},
        {'name': 'Google Pixel 8', 'price': 699.99, 'category_id': smartphones_cat.id,
         'brand': 'Google', 'stock': 42, 'rating': 4.4,
         'description': 'Compact Pixel with Tensor G3 chip'},
        {'name': 'OnePlus 12', 'price': 799.99, 'category_id': smartphones_cat.id,
         'brand': 'OnePlus', 'stock': 28, 'rating': 4.5,
         'description': 'Fast charging, Snapdragon 8 Gen 3'},
        {'name': 'Xiaomi 14 Pro', 'price': 899.99, 'category_id': smartphones_cat.id,
         'brand': 'Xiaomi', 'stock': 25, 'rating': 4.3,
         'description': 'Leica camera system, flagship specs'},

        # Tablets
        {'name': 'iPad Pro 12.9"', 'price': 1099.99, 'category_id': tablets_cat.id,
         'brand': 'Apple', 'stock': 30, 'rating': 4.8,
         'description': 'Powerful tablet with M2 chip, Liquid Retina XDR'},
        {'name': 'iPad Air', 'price': 599.99, 'category_id': tablets_cat.id,
         'brand': 'Apple', 'stock': 40, 'rating': 4.6,
         'description': 'Thin and light with M1 chip'},
        {'name': 'iPad 10th Gen', 'price': 449.99, 'category_id': tablets_cat.id,
         'brand': 'Apple', 'stock': 50, 'rating': 4.4,
         'description': 'Redesigned iPad with all-screen display'},
        {'name': 'Samsung Galaxy Tab S9', 'price': 799.99, 'category_id': tablets_cat.id,
         'brand': 'Samsung', 'stock': 35, 'rating': 4.5,
         'description': 'Android tablet with S Pen included'},
        {'name': 'Microsoft Surface Pro 9', 'price': 999.99, 'category_id': tablets_cat.id,
         'brand': 'Microsoft', 'stock': 25, 'rating': 4.7,
         'description': '2-in-1 tablet with Intel Core i5'},
        {'name': 'Lenovo Tab P12', 'price': 499.99, 'category_id': tablets_cat.id,
         'brand': 'Lenovo', 'stock': 30, 'rating': 4.2,
         'description': 'Large screen tablet for entertainment'},

        # Audio
        {'name': 'AirPods Pro 2nd Gen', 'price': 249.99, 'category_id': audio_cat.id,
         'brand': 'Apple', 'stock': 100, 'rating': 4.7,
         'description': 'Premium wireless earbuds with ANC'},
        {'name': 'Sony WH-1000XM5', 'price': 399.99, 'category_id': audio_cat.id,
         'brand': 'Sony', 'stock': 60, 'rating': 4.8,
         'description': 'Industry-leading noise cancelling headphones'},
        {'name': 'Bose QuietComfort Ultra', 'price': 429.99, 'category_id': audio_cat.id,
         'brand': 'Bose', 'stock': 45, 'rating': 4.6,
         'description': 'Premium comfort and noise cancellation'},
        {'name': 'Samsung Galaxy Buds2 Pro', 'price': 229.99, 'category_id': audio_cat.id,
         'brand': 'Samsung', 'stock': 80, 'rating': 4.4,
         'description': 'Wireless earbuds with 360 audio'},
        {'name': 'Beats Studio Pro', 'price': 349.99, 'category_id': audio_cat.id,
         'brand': 'Beats', 'stock': 55, 'rating': 4.3,
         'description': 'Over-ear headphones with spatial audio'},
        {'name': 'Jabra Elite 85t', 'price': 229.99, 'category_id': audio_cat.id,
         'brand': 'Jabra', 'stock': 40, 'rating': 4.5,
         'description': 'True wireless earbuds with ANC'},
        {'name': 'Sennheiser Momentum 4', 'price': 379.99, 'category_id': audio_cat.id,
         'brand': 'Sennheiser', 'stock': 35, 'rating': 4.7,
         'description': 'Audiophile wireless headphones'},

        # Accessories
        {'name': 'Magic Keyboard for iPad', 'price': 299.99, 'category_id': accessories_cat.id,
         'brand': 'Apple', 'stock': 40, 'rating': 4.6,
         'description': 'Floating design keyboard with trackpad'},
        {'name': 'Logitech MX Master 3S', 'price': 99.99, 'category_id': accessories_cat.id,
         'brand': 'Logitech', 'stock': 75, 'rating': 4.8,
         'description': 'Premium wireless mouse for productivity'},
        {'name': 'Apple Magic Mouse', 'price': 79.99, 'category_id': accessories_cat.id,
         'brand': 'Apple', 'stock': 60, 'rating': 4.2,
         'description': 'Multi-touch wireless mouse'},
        {'name': 'Samsung T7 SSD 1TB', 'price': 129.99, 'category_id': accessories_cat.id,
         'brand': 'Samsung', 'stock': 90, 'rating': 4.7,
         'description': 'Portable solid state drive'},
        {'name': 'Anker PowerCore 20000', 'price': 49.99, 'category_id': accessories_cat.id,
         'brand': 'Anker', 'stock': 120, 'rating': 4.6,
         'description': 'High capacity portable charger'},
        {'name': 'Belkin USB-C Hub', 'price': 79.99, 'category_id': accessories_cat.id,
         'brand': 'Belkin', 'stock': 85, 'rating': 4.4,
         'description': '7-in-1 multiport adapter'},
        {'name': 'Razer DeathAdder V3', 'price': 69.99, 'category_id': accessories_cat.id,
         'brand': 'Razer', 'stock': 70, 'rating': 4.5,
         'description': 'Ergonomic gaming mouse'},
        {'name': 'HyperX Alloy Elite 2', 'price': 129.99, 'category_id': accessories_cat.id,
         'brand': 'HyperX', 'stock': 50, 'rating': 4.6,
         'description': 'Mechanical gaming keyboard'},

        # Gaming
        {'name': 'PlayStation 5', 'price': 499.99, 'category_id': gaming_cat.id,
         'brand': 'Sony', 'stock': 20, 'rating': 4.9,
         'description': 'Next-gen gaming console with 4K gaming'},
        {'name': 'Xbox Series X', 'price': 499.99, 'category_id': gaming_cat.id,
         'brand': 'Microsoft', 'stock': 25, 'rating': 4.8,
         'description': 'Powerful gaming console with Game Pass'},
        {'name': 'Nintendo Switch OLED', 'price': 349.99, 'category_id': gaming_cat.id,
         'brand': 'Nintendo', 'stock': 40, 'rating': 4.7,
         'description': 'Hybrid console with vibrant OLED screen'},
        {'name': 'Steam Deck', 'price': 399.99, 'category_id': gaming_cat.id,
         'brand': 'Valve', 'stock': 30, 'rating': 4.6,
         'description': 'Handheld gaming PC'},
        {'name': 'ASUS ROG Swift Monitor', 'price': 799.99, 'category_id': gaming_cat.id,
         'brand': 'ASUS', 'stock': 15, 'rating': 4.8,
         'description': '27-inch 240Hz gaming monitor'},
        {'name': 'Razer Kraken Headset', 'price': 79.99, 'category_id': gaming_cat.id,
         'brand': 'Razer', 'stock': 65, 'rating': 4.4,
         'description': 'Gaming headset with 7.1 surround sound'},
        {'name': 'Elgato Stream Deck', 'price': 149.99, 'category_id': gaming_cat.id,
         'brand': 'Elgato', 'stock': 35, 'rating': 4.7,
         'description': 'Customizable control for streaming'},
        {'name': 'Logitech G Pro Wireless', 'price': 129.99, 'category_id': gaming_cat.id,
         'brand': 'Logitech', 'stock': 55, 'rating': 4.8,
         'description': 'Professional gaming mouse'},
    ]

    for prod_data in products_data:
        product = Product(**prod_data)
        db.session.add(product)

    db.session.commit()

    # Add some sample orders
    orders_data = [
        {'user_id': 4, 'product_id': 1, 'quantity': 1, 'total_price': 2499.99, 'status': 'completed'},
        {'user_id': 4, 'product_id': 9, 'quantity': 1, 'total_price': 999.99, 'status': 'shipped'},
        {'user_id': 5, 'product_id': 24, 'quantity': 2, 'total_price': 499.98, 'status': 'pending'},
    ]

    for order_data in orders_data:
        order = Order(**order_data)
        db.session.add(order)

    db.session.commit()

    # Add some sample reviews
    reviews_data = [
        {'product_id': 1, 'user_id': 4, 'rating': 5, 'comment': 'Amazing laptop! Best purchase ever.'},
        {'product_id': 1, 'user_id': 5, 'rating': 4, 'comment': 'Great performance but a bit pricey.'},
        {'product_id': 9, 'user_id': 4, 'rating': 5, 'comment': 'Love the camera quality!'},
        {'product_id': 24, 'user_id': 5, 'rating': 5, 'comment': 'Best noise cancellation on the market.'},
    ]

    for review_data in reviews_data:
        review = Review(**review_data)
        db.session.add(review)

    db.session.commit()

    print("Database populated successfully!")
    print(f"Categories: {Category.query.count()}")
    print(f"Users: {User.query.count()}")
    print(f"Products: {Product.query.count()}")
    print(f"Orders: {Order.query.count()}")
    print(f"Reviews: {Review.query.count()}")
