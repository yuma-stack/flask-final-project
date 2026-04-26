"""
Validation utilities for input sanitization and security checks.
Separates validation logic from routes for better testability.
"""

import re
from typing import Tuple


def validate_password_strength(password: str) -> Tuple[bool, str]:
    """
    Validate password strength requirements.
    
    Requirements:
    - Minimum 8 characters
    - At least one uppercase letter
    - At least one lowercase letter
    - At least one digit
    - At least one special character
    
    Args:
        password (str): Password to validate
    
    Returns:
        Tuple[bool, str]: (is_valid, message)
    """
    if not password:
        return False, "Password is required"
    
    if len(password) < 8:
        return False, "Password must be at least 8 characters long"
    
    if len(password) > 128:
        return False, "Password must be less than 128 characters"
    
    if not re.search(r'[A-Z]', password):
        return False, "Password must contain at least one uppercase letter"
    
    if not re.search(r'[a-z]', password):
        return False, "Password must contain at least one lowercase letter"
    
    if not re.search(r'\d', password):
        return False, "Password must contain at least one digit"
    
    if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        return False, "Password must contain at least one special character (!@#$%^&*)"
    
    return True, "Password is strong"


def validate_email(email: str) -> Tuple[bool, str]:
    """
    Validate email format using regex.
    
    Args:
        email (str): Email to validate
    
    Returns:
        Tuple[bool, str]: (is_valid, message)
    """
    if not email:
        return False, "Email is required"
    
    email = email.strip().lower()
    
    # RFC 5322 simplified pattern
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    
    if not re.match(pattern, email):
        return False, "Invalid email format"
    
    if len(email) > 150:
        return False, "Email is too long"
    
    return True, "Email is valid"


def validate_product_data(name: str, price: float, stock: int, description: str = None) -> Tuple[bool, str]:
    """
    Validate product data for create/edit operations.
    
    Args:
        name (str): Product name
        price (float): Product price
        stock (int): Stock quantity
        description (str, optional): Product description
    
    Returns:
        Tuple[bool, str]: (is_valid, message)
    """
    # Validate name
    if not name or not name.strip():
        return False, "Product name is required"
    
    name = name.strip()
    if len(name) < 2:
        return False, "Product name must be at least 2 characters"
    
    if len(name) > 150:
        return False, "Product name must be less than 150 characters"
    
    # Validate price
    try:
        price = float(price)
    except (ValueError, TypeError):
        return False, "Price must be a valid number"
    
    if price < 0.01:
        return False, "Price must be at least $0.01"
    
    if price > 999999.99:
        return False, "Price is too high"
    
    # Validate stock
    try:
        stock = int(stock)
    except (ValueError, TypeError):
        return False, "Stock must be a valid whole number"
    
    if stock < 0:
        return False, "Stock cannot be negative"
    
    if stock > 999999:
        return False, "Stock quantity is too high"
    
    # Validate description (optional)
    if description:
        description = description.strip()
        if len(description) > 2000:
            return False, "Description is too long (max 2000 characters)"
    
    return True, "Product data is valid"


def validate_quantity(quantity: any, max_stock: int) -> Tuple[bool, str]:
    """
    Validate cart quantity.
    
    Args:
        quantity: Quantity value
        max_stock (int): Maximum available stock
    
    Returns:
        Tuple[bool, str]: (is_valid, message)
    """
    try:
        quantity = int(quantity)
    except (ValueError, TypeError):
        return False, "Quantity must be a whole number"
    
    if quantity < 1:
        return False, "Quantity must be at least 1"
    
    if quantity > max_stock:
        return False, f"Quantity exceeds available stock ({max_stock} available)"
    
    if quantity > 999:
        return False, "Quantity is too high"
    
    return True, "Quantity is valid"


def sanitize_search_query(query: str, max_length: int = 100) -> str:
    """
    Sanitize search query to prevent injection and limit length.
    
    Args:
        query (str): User search input
        max_length (int): Maximum length
    
    Returns:
        str: Sanitized query
    """
    if not query:
        return ""
    
    query = query.strip()
    
    # Remove special characters used in SQL injection
    # Keep alphanumeric, spaces, and basic punctuation
    query = re.sub(r'[;\'"]', '', query)
    
    # Limit length
    query = query[:max_length]
    
    return query


def validate_category_name(name: str) -> Tuple[bool, str]:
    """
    Validate category name.
    
    Args:
        name (str): Category name
    
    Returns:
        Tuple[bool, str]: (is_valid, message)
    """
    if not name or not name.strip():
        return False, "Category name is required"
    
    name = name.strip()
    
    if len(name) < 2:
        return False, "Category name must be at least 2 characters"
    
    if len(name) > 100:
        return False, "Category name must be less than 100 characters"
    
    # Only allow alphanumeric, spaces, and hyphens
    if not re.match(r'^[a-zA-Z0-9\s\-]+$', name):
        return False, "Category name can only contain letters, numbers, spaces, and hyphens"
    
    return True, "Category name is valid"


def validate_user_name(name: str) -> Tuple[bool, str]:
    """
    Validate user name.
    
    Args:
        name (str): User name
    
    Returns:
        Tuple[bool, str]: (is_valid, message)
    """
    if not name or not name.strip():
        return False, "Name is required"
    
    name = name.strip()
    
    if len(name) < 2:
        return False, "Name must be at least 2 characters"
    
    if len(name) > 100:
        return False, "Name must be less than 100 characters"
    
    # Allow letters, spaces, hyphens, and apostrophes
    if not re.match(r"^[a-zA-Z\s\-']+$", name):
        return False, "Name can only contain letters, spaces, hyphens, and apostrophes"
    
    return True, "Name is valid"
