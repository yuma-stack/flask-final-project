"""
seed.py – Populate the database with sample data.
Run: python seed.py

This script seeds the database with:
- Admin and regular users with strong passwords
- Multiple product categories
- Sample products with images and descriptions
- Test data for development and testing
"""
from app import create_app
from app.models import db, User, Category, Product
from flask_bcrypt import Bcrypt
from app.utils import validate_password_strength

app  = create_app('development')
bcrypt = Bcrypt(app)

def create_user(name, email, password, role='user'):
    """
    Create a user with validated password.
    
    Args:
        name: User's full name
        email: User's email address
        password: User's password (will be validated)
        role: 'user' or 'admin'
    
    Returns:
        User object with hashed password
    """
    # Validate password strength
    is_valid, message = validate_password_strength(password)
    if not is_valid:
        raise ValueError(f"Password validation failed: {message}")
    
    # Hash password
    password_hash = bcrypt.generate_password_hash(password).decode('utf-8')
    
    # Create user
    user = User(
        name=name,
        email=email,
        password_hash=password_hash,
        role=role
    )
    return user

with app.app_context():
    # Drop and recreate all tables
    db.drop_all()
    db.create_all()
    print("✅ Tables created successfully.")

    # ── Categories ──────────────────────────────────────
    categories_data = [
        'Electronics',
        'Fashion',
        'Home & Garden',
        'Sports & Outdoors',
        'Books & Media'
    ]
    categories = [Category(name=cat) for cat in categories_data]
    db.session.add_all(categories)
    db.session.flush()
    print(f"✅ {len(categories)} categories seeded.")

    # ── Users (Admin & Customers) ────────────────────────
    # Admin users
    admin_user = create_user(
        name='Admin User',
        email='admin@shopkh.com',
        password='Admin123!',  # Strong password: 8+ chars, uppercase, lowercase, digit, special
        role='admin'
    )
    
    # Regular customer users
    customer1 = create_user(
        name='Sokha Pich',
        email='sokha.pich@shopkh.com',
        password='Customer123!',
        role='user'
    )
    
    customer2 = create_user(
        name='Tola San',
        email='tola.san@shopkh.com',
        password='Customer456!',
        role='user'
    )
    
    customer3 = create_user(
        name='Dara Mony',
        email='dara.mony@shopkh.com',
        password='Customer789!',
        role='user'
    )
    
    customer4 = create_user(
        name='Srey Mom',
        email='srey.mom@shopkh.com',
        password='Customer012!',
        role='user'
    )
    
    customer5 = create_user(
        name='Khmer Shop Owner',
        email='owner@shopkh.com',
        password='Owner2026!',
        role='user'
    )
    
    all_users = [admin_user, customer1, customer2, customer3, customer4, customer5]
    db.session.add_all(all_users)
    db.session.flush()
    print(f"✅ {len(all_users)} users created (1 admin + {len(all_users)-1} customers).")

    # ── Products ─────────────────────────────────────────
    # Create products organized by category
    electronics_cat = categories[0]  # Electronics
    fashion_cat = categories[1]      # Fashion
    home_cat = categories[2]         # Home & Garden
    sports_cat = categories[3]       # Sports & Outdoors
    books_cat = categories[4]        # Books & Media
    
    products = [
        # Electronics
        Product(
            name        = 'Sony WH-1000XM5 Headphones',
            description = 'Industry-leading noise cancelling headphones with 30-hour battery life and crystal-clear hands-free calling.',
            price       = 299.99,
            stock       = 25,
            image_url   = 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=600&q=80',
            category_id = electronics_cat.id
        ),
        Product(
            name        = 'Apple MacBook Air M2',
            description = 'Supercharged by the next-generation M2 chip. Strikingly thin design, 18-hour battery, and a higher-resolution display.',
            price       = 1099.00,
            stock       = 10,
            image_url   = 'https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=600&q=80',
            category_id = electronics_cat.id
        ),
        Product(
            name        = 'Samsung 65" 4K QLED TV',
            description = 'Quantum Dot technology delivers over a billion shades of brilliant color. Smart TV with built-in streaming apps.',
            price       = 799.00,
            stock       = 8,
            image_url   = 'https://images.unsplash.com/photo-1593784991095-a205069470b6?w=600&q=80',
            category_id = electronics_cat.id
        ),
        Product(
            name        = 'DJI Air 3 Drone',
            description = 'Pro-level camera drone with 46-minute flight time and 48MP camera. Perfect for aerial photography.',
            price       = 1199.00,
            stock       = 5,
            image_url   = 'https://images.unsplash.com/photo-1606986628025-35d57e735ae000600&q=80',
            category_id = electronics_cat.id
        ),
        
        # Fashion
        Product(
            name        = 'Classic Linen Shirt',
            description = 'Breathable premium linen shirt perfect for Cambodia\'s tropical climate. Available in multiple colors.',
            price       = 49.99,
            stock       = 60,
            image_url   = 'https://images.unsplash.com/photo-1602810318383-e386cc2a3ccf?w=600&q=80',
            category_id = fashion_cat.id
        ),
        Product(
            name        = 'Leather Crossbody Bag',
            description = 'Handcrafted genuine leather crossbody bag with adjustable strap. Minimalist design meets everyday functionality.',
            price       = 89.99,
            stock       = 30,
            image_url   = 'https://images.unsplash.com/photo-1548036328-c9fa89d128fa?w=600&q=80',
            category_id = fashion_cat.id
        ),
        Product(
            name        = 'Khmer Silk Scarf',
            description = 'Traditional Khmer silk scarf with intricate patterns. Handmade by local artisans. Great souvenir.',
            price       = 34.99,
            stock       = 50,
            image_url   = 'https://images.unsplash.com/photo-1494229602894-5f85b9f01a50?w=600&q=80',
            category_id = fashion_cat.id
        ),
        Product(
            name        = 'Durable Canvas Sneakers',
            description = 'Comfortable everyday canvas sneakers. Lightweight and breathable. Perfect for tropical weather.',
            price       = 64.99,
            stock       = 40,
            image_url   = 'https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=600&q=80',
            category_id = fashion_cat.id
        ),
        
        # Home & Garden
        Product(
            name        = 'Bamboo Dining Table Set',
            description = 'Eco-friendly bamboo dining set for 4 people. Natural finish with sturdy construction.',
            price       = 299.99,
            stock       = 12,
            image_url   = 'https://images.unsplash.com/photo-1555041469-a586c61ea9bc?w=600&q=80',
            category_id = home_cat.id
        ),
        Product(
            name        = 'Ceramic Serving Dishes',
            description = 'Set of 6 hand-painted ceramic serving dishes. Perfect for Khmer traditional meals.',
            price       = 79.99,
            stock       = 20,
            image_url   = 'https://images.unsplash.com/photo-1578500494198-246f612d03b3?w=600&q=80',
            category_id = home_cat.id
        ),
        Product(
            name        = 'Indoor Plant Starter Kit',
            description = 'Set of 3 low-maintenance indoor plants with pots and soil. Perfect for beginners.',
            price       = 49.99,
            stock       = 35,
            image_url   = 'https://images.unsplash.com/photo-1585241701494-f62adc0efcf5?w=600&q=80',
            category_id = home_cat.id
        ),
        
        # Sports & Outdoors
        Product(
            name        = 'Professional Yoga Mat',
            description = 'Non-slip eco-friendly yoga mat with carrying strap. Perfect for yoga or exercise.',
            price       = 39.99,
            stock       = 45,
            image_url   = 'https://images.unsplash.com/photo-1506126613408-eca07ce68773?w=600&q=80',
            category_id = sports_cat.id
        ),
        Product(
            name        = 'Portable Camping Tent',
            description = '4-person waterproof camping tent. Easy setup and durable materials for outdoor adventures.',
            price       = 129.99,
            stock       = 15,
            image_url   = 'https://images.unsplash.com/photo-1478131143081-80f7f84ca84d?w=600&q=80',
            category_id = sports_cat.id
        ),
        Product(
            name        = 'Mountain Bike',
            description = '21-speed mountain bike with suspension. Great for trails and rough terrain in Cambodia.',
            price       = 399.99,
            stock       = 8,
            image_url   = 'https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=600&q=80',
            category_id = sports_cat.id
        ),
        
        # Books & Media
        Product(
            name        = 'Khmer Language Learning Book',
            description = 'Complete guide to learning Khmer language with pronunciation and cultural notes.',
            price       = 29.99,
            stock       = 25,
            image_url   = 'https://images.unsplash.com/photo-1507842217343-583f20270319?w=600&q=80',
            category_id = books_cat.id
        ),
        Product(
            name        = 'Cambodia Travel Guide',
            description = 'Comprehensive travel guide covering temples, cities, and hidden gems across Cambodia.',
            price       = 24.99,
            stock       = 30,
            image_url   = 'https://images.unsplash.com/photo-1507842217343-583f20270319?w=600&q=80',
            category_id = books_cat.id
        ),
    ]
    db.session.add_all(products)
    db.session.commit()
    print(f"✅ {len(products)} products seeded across {len(categories)} categories.")

    # ── Summary ────────────────────────────────────────────
    print("\n🎉 Database seeded successfully!")
    print("─" * 50)
    print("ADMIN LOGIN CREDENTIALS:")
    print("  Email:    admin@shopkh.com")
    print("  Password: Admin123!")
    print("─" * 50)
    print("CUSTOMER LOGIN CREDENTIALS:")
    customers_login = [
        ("sokha.pich@shopkh.com", "Customer123!"),
        ("tola.san@shopkh.com", "Customer456!"),
        ("dara.mony@shopkh.com", "Customer789!"),
        ("srey.mom@shopkh.com", "Customer012!"),
        ("owner@shopkh.com", "Owner2026!"),
    ]
    for email, password in customers_login:
        print(f"  {email} / {password}")
    print("─" * 50)
    print(f"Total: {len(all_users)} users + {len(products)} products")
    print("─" * 50)
