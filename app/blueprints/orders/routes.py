from flask import render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app.blueprints.orders import orders_bp
from app.models import db, Cart, Order, OrderItem, Product
from sqlalchemy.orm import selectinload, joinedload


@orders_bp.route('/checkout', methods=['GET', 'POST'])
@login_required
def checkout():
    items = Cart.query.filter_by(user_id=current_user.id).all()
    if not items:
        flash('Your cart is empty.', 'warning')
        return redirect(url_for('cart.view'))

    total = sum(item.subtotal() for item in items)

    if request.method == 'POST':
        try:
            # Use nested transaction for atomic checkout
            with db.session.begin_nested():
                # Validate stock before any modifications
                for item in items:
                    if item.quantity > item.product.stock:
                        flash(f'"{item.product.name}" has insufficient stock.', 'danger')
                        return redirect(url_for('cart.view'))

                # Create order within transaction
                order = Order(user_id=current_user.id, total_price=total, status='pending')
                db.session.add(order)
                db.session.flush()  # get order.id

                # Add order items and reduce stock atomically
                for item in items:
                    order_item = OrderItem(
                        order_id=order.id,
                        product_id=item.product_id,
                        quantity=item.quantity,
                        price=item.product.price
                    )
                    db.session.add(order_item)
                    # Reduce stock
                    item.product.stock -= item.quantity
                    db.session.delete(item)

            # Commit the entire transaction
            db.session.commit()
            flash(f'Order #{order.id} placed successfully!', 'success')
            return redirect(url_for('orders.detail', order_id=order.id))
        
        except Exception as e:
            db.session.rollback()
            flash('An error occurred while processing your order. Please try again.', 'danger')
            return redirect(url_for('cart.view'))

    return render_template('checkout.html', items=items, total=total)


@orders_bp.route('/')
@login_required
def history():
    page = request.args.get('page', 1, type=int)
    orders = Order.query.options(
        selectinload(Order.items).joinedload(OrderItem.product)
    ).filter_by(user_id=current_user.id)\
     .order_by(Order.created_at.desc())\
     .paginate(page=page, per_page=10, error_out=False)
    return render_template('orders/history.html', orders=orders)


@orders_bp.route('/<int:order_id>')
@login_required
def detail(order_id):
    order = Order.query.options(
        selectinload(Order.items).joinedload(OrderItem.product)
    ).get_or_404(order_id)
    if order.user_id != current_user.id and not current_user.is_admin():
        flash('Unauthorized.', 'danger')
        return redirect(url_for('index'))
    return render_template('orders/detail.html', order=order)
