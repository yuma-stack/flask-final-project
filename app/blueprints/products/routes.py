from flask import render_template, redirect, url_for, flash, request, abort
from flask_login import login_required, current_user
from app.blueprints.products import products_bp
from app.models import db, Product, Category
from functools import wraps
from sqlalchemy.orm import joinedload, selectinload
from app.utils import validate_product_data, sanitize_search_query
from datetime import datetime


def admin_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if not current_user.is_authenticated or not current_user.is_admin():
            abort(403)
        return f(*args, **kwargs)
    return decorated


@products_bp.route('/')
def list():
    q           = sanitize_search_query(request.args.get('q', '').strip())
    category_id = request.args.get('category', type=int)
    page        = request.args.get('page', 1, type=int)

    query = Product.query.options(joinedload(Product.category)).filter(
        Product.stock > 0,
        Product.is_deleted == False
    )

    if q:
        query = query.filter(Product.name.ilike(f'%{q}%'))
    if category_id:
        query = query.filter_by(category_id=category_id)

    products   = query.paginate(page=page, per_page=12, error_out=False)
    categories = Category.query.all()

    return render_template('products/list.html',
                           products=products,
                           categories=categories,
                           q=q,
                           selected_category=category_id)


@products_bp.route('/<int:product_id>')
def detail(product_id):
    product  = Product.query.options(joinedload(Product.category)).filter_by(
        id=product_id,
        is_deleted=False
    ).first_or_404()
    related  = Product.query.options(joinedload(Product.category)).filter(
        Product.category_id == product.category_id,
        Product.id != product.id,
        Product.stock > 0,
        Product.is_deleted == False
    ).limit(4).all()
    return render_template('products/detail.html', product=product, related=related)


@products_bp.route('/create', methods=['GET', 'POST'])
@login_required
@admin_required
def create():
    categories = Category.query.all()
    if request.method == 'POST':
        name        = request.form.get('name', '').strip()
        description = request.form.get('description', '').strip()
        price       = request.form.get('price', 0, type=float)
        stock       = request.form.get('stock', 0, type=int)
        image_url   = request.form.get('image_url', '').strip()
        category_id = request.form.get('category_id', type=int)

        # Validate product data
        is_valid, message = validate_product_data(name, price, stock, description)
        if not is_valid:
            flash(message, 'danger')
        elif not category_id:
            flash('Please select a category.', 'danger')
        else:
            product = Product(name=name, description=description,
                              price=price, stock=stock,
                              image_url=image_url, category_id=category_id)
            db.session.add(product)
            db.session.commit()
            flash('Product created successfully!', 'success')
            return redirect(url_for('admin.dashboard'))

    return render_template('admin/product_form.html', product=None, categories=categories)


@products_bp.route('/<int:product_id>/edit', methods=['GET', 'POST'])
@login_required
@admin_required
def edit(product_id):
    product    = Product.query.get_or_404(product_id)
    categories = Category.query.all()

    if request.method == 'POST':
        name        = request.form.get('name', '').strip()
        description = request.form.get('description', '').strip()
        price       = request.form.get('price', 0, type=float)
        stock       = request.form.get('stock', 0, type=int)
        image_url   = request.form.get('image_url', '').strip()
        category_id = request.form.get('category_id', type=int)

        # Validate product data
        is_valid, message = validate_product_data(name, price, stock, description)
        if not is_valid:
            flash(message, 'danger')
        elif not category_id:
            flash('Please select a category.', 'danger')
        else:
            product.name        = name
            product.description = description
            product.price       = price
            product.stock       = stock
            product.image_url   = image_url
            product.category_id = category_id
            db.session.commit()
            flash('Product updated successfully!', 'success')
            return redirect(url_for('admin.dashboard'))

    return render_template('admin/product_form.html', product=product, categories=categories)


@products_bp.route('/<int:product_id>/delete', methods=['POST'])
@login_required
@admin_required
def delete(product_id):
    product = Product.query.get_or_404(product_id)
    product.is_deleted = True
    product.deleted_at = datetime.utcnow()
    db.session.commit()
    flash('Product deleted.', 'info')
    return redirect(url_for('admin.dashboard'))
