from flask import render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user
from app.blueprints.auth import auth_bp
from app.models import db, User
from app import bcrypt, limiter
from app.utils import validate_password_strength, validate_email, validate_user_name


@auth_bp.route('/login', methods=['GET', 'POST'])
@limiter.limit("5 per minute")
def login():
    if current_user.is_authenticated:
        return redirect(url_for('index'))

    if request.method == 'POST':
        action = request.form.get('action')

        if action == 'login':
            email    = request.form.get('email', '').strip()
            password = request.form.get('password', '')

            user = User.query.filter_by(email=email).first()
            if user and bcrypt.check_password_hash(user.password_hash, password):
                login_user(user)
                flash(f'Welcome back, {user.name}!', 'success')
                next_page = request.args.get('next')
                return redirect(next_page or url_for('index'))
            else:
                flash('Invalid email or password.', 'danger')

        elif action == 'register':
            name     = request.form.get('reg_name', '').strip()
            email    = request.form.get('reg_email', '').strip()
            password = request.form.get('reg_password', '')
            confirm  = request.form.get('reg_confirm', '')

            # Validate name
            name_valid, name_msg = validate_user_name(name)
            if not name_valid:
                flash(name_msg, 'danger')
            # Validate email
            elif not email:
                flash('Email is required.', 'danger')
            else:
                email_valid, email_msg = validate_email(email)
                if not email_valid:
                    flash(email_msg, 'danger')
                # Validate password strength
                elif not password:
                    flash('Password is required.', 'danger')
                else:
                    pwd_valid, pwd_msg = validate_password_strength(password)
                    if not pwd_valid:
                        flash(pwd_msg, 'danger')
                    elif password != confirm:
                        flash('Passwords do not match.', 'danger')
                    elif User.query.filter_by(email=email).first():
                        flash('Email already registered.', 'danger')
                    else:
                        hashed = bcrypt.generate_password_hash(password).decode('utf-8')
                        user = User(name=name, email=email, password_hash=hashed)
                        db.session.add(user)
                        db.session.commit()
                        login_user(user)
                        flash(f'Account created! Welcome, {user.name}!', 'success')
                        return redirect(url_for('index'))

    return render_template('auth/login.html')


@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('index'))
