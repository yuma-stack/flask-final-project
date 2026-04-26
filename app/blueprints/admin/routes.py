from flask import render_template, redirect, url_for, flash, request, abort
from flask_login import login_required, current_user
from functools import wraps
from app.blueprints.admin import admin_bp
from app.models import db, Product, Order, User, Category, OrderItem
from sqlalchemy.orm import joinedload, selectinload
from app.utils import validate_category_name


def admin_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if not current_user.is_authenticated or not current_user.is_admin():
            abort(403)
        return f(*args, **kwargs)
    return decorated


@admin_bp.route('/')
@login_required
@admin_required
def dashboard():
    page = request.args.get('page', 1, type=int)
    
    # Eager load products with categories to prevent N+1 queries
    # Show all products (including soft-deleted) for admin review
    products = Product.query.options(
        joinedload(Product.category)
    ).order_by(Product.created_at.desc()).paginate(page=page, per_page=20, error_out=False)
    
    # Eager load orders with users and items with products to prevent N+1 queries
    orders = Order.query.options(
        joinedload(Order.user),
        selectinload(Order.items).joinedload(OrderItem.product)
    ).order_by(Order.created_at.desc()).limit(20).all()
    
    categories     = Category.query.all()
    total_products = Product.query.filter_by(is_deleted=False).count()  # Count only active products
    total_orders   = Order.query.count()
    total_users    = User.query.count()
    pending_orders = Order.query.filter_by(status='pending').count()

    return render_template('admin/dashboard.html',
                           products=products,
                           orders=orders,
                           categories=categories,
                           total_products=total_products,
                           total_orders=total_orders,
                           total_users=total_users,
                           pending_orders=pending_orders)


@admin_bp.route('/orders/<int:order_id>/status', methods=['POST'])
@login_required
@admin_required
def update_order_status(order_id):
    order  = Order.query.get_or_404(order_id)
    status = request.form.get('status')
    valid  = ['pending', 'processing', 'shipped', 'delivered', 'cancelled']
    if status in valid:
        order.status = status
        db.session.commit()
        flash(f'Order #{order.id} status updated to {status}.', 'success')
    else:
        flash('Invalid status.', 'danger')
    return redirect(url_for('admin.dashboard'))


@admin_bp.route('/categories/create', methods=['POST'])
@login_required
@admin_required
def create_category():
    name = request.form.get('name', '').strip()
    
    is_valid, message = validate_category_name(name)
    if not is_valid:
        flash(message, 'danger')
    elif Category.query.filter_by(name=name).first():
        flash('Category already exists.', 'warning')
    else:
        db.session.add(Category(name=name))
        db.session.commit()
        flash('Category created.', 'success')
    
    return redirect(url_for('admin.dashboard'))
