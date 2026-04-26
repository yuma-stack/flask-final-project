from flask import render_template, redirect, url_for, flash, request, jsonify
from flask_login import login_required, current_user
from app.blueprints.cart import cart_bp
from app.models import db, Cart, Product
from sqlalchemy.orm import joinedload
from app.utils import validate_quantity


@cart_bp.route('/')
@login_required
def view():
    # Eager load products to prevent N+1 queries
    items = Cart.query.options(
        joinedload(Cart.product)
    ).filter_by(user_id=current_user.id).all()
    total = sum(item.subtotal() for item in items)
    return render_template('cart.html', items=items, total=total)


@cart_bp.route('/add', methods=['POST'])
@login_required
def add():
    product_id = request.form.get('product_id', type=int)
    quantity   = request.form.get('quantity', 1, type=int)

    product = Product.query.get_or_404(product_id)

    # Validate quantity against available stock
    is_valid, message = validate_quantity(quantity, product.stock)
    if not is_valid:
        flash(message, 'danger')
        return redirect(url_for('products.detail', product_id=product_id))

    existing = Cart.query.filter_by(
        user_id=current_user.id, product_id=product_id
    ).first()

    if existing:
        # Prevent exceeding stock when adding to existing item
        new_quantity = existing.quantity + quantity
        if new_quantity > product.stock:
            flash(f'Not enough stock. Maximum available: {product.stock - existing.quantity}', 'danger')
            return redirect(url_for('products.detail', product_id=product_id))
        existing.quantity = new_quantity
    else:
        cart_item = Cart(user_id=current_user.id,
                         product_id=product_id,
                         quantity=quantity)
        db.session.add(cart_item)

    db.session.commit()
    flash(f'"{product.name}" added to cart!', 'success')
    return redirect(url_for('cart.view'))


@cart_bp.route('/update/<int:item_id>', methods=['POST'])
@login_required
def update(item_id):
    item     = Cart.query.get_or_404(item_id)
    quantity = request.form.get('quantity', type=int)

    if item.user_id != current_user.id:
        flash('Unauthorized.', 'danger')
        return redirect(url_for('cart.view'))

    if quantity and quantity > 0:
        # Validate new quantity against available stock
        is_valid, message = validate_quantity(quantity, item.product.stock)
        if not is_valid:
            flash(message, 'danger')
        else:
            item.quantity = quantity
            db.session.commit()
    else:
        db.session.delete(item)
        db.session.commit()

    return redirect(url_for('cart.view'))


@cart_bp.route('/remove/<int:item_id>', methods=['POST'])
@login_required
def remove(item_id):
    item = Cart.query.get_or_404(item_id)
    if item.user_id != current_user.id:
        flash('Unauthorized.', 'danger')
    else:
        db.session.delete(item)
        db.session.commit()
        flash('Item removed from cart.', 'info')
    return redirect(url_for('cart.view'))
