from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user
from app.models import User, Doctor, db
from app.forms import LoginForm, RegistrationForm, DoctorLoginForm

bp = Blueprint('auth', __name__)

@bp.route('/login', methods=['GET', 'POST'])
def login():
    """User login"""
    if current_user.is_authenticated:
        return redirect(url_for('main.index'))
    
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        
        if user is None or not user.check_password(form.password.data):
            flash('Invalid username or password', 'error')
            return redirect(url_for('auth.login'))
        
        if not user.is_active:
            flash('Your account has been deactivated', 'error')
            return redirect(url_for('auth.login'))
        
        login_user(user, remember=form.remember_me.data)
        
        next_page = request.args.get('next')
        if not next_page or url_has_allowed_host_and_scheme(next_page):
            next_page = url_for('main.index')
        
        flash(f'Welcome back, {user.username}!', 'success')
        return redirect(next_page)
    
    return render_template('auth/login.hbs', form=form)


@bp.route('/register', methods=['GET', 'POST'])
def register():
    """User registration"""
    if current_user.is_authenticated:
        return redirect(url_for('main.index'))
    
    form = RegistrationForm()
    if form.validate_on_submit():
        user = User(
            username=form.username.data,
            email=form.email.data,
            name=form.name.data,
            phone=form.phone.data,
            role='patient'
        )
        user.set_password(form.password.data)
        
        db.session.add(user)
        db.session.commit()
        
        flash('Congratulations, you are now registered! Please log in.', 'success')
        return redirect(url_for('auth.login'))
    
    return render_template('auth/register.hbs', form=form)


@bp.route('/doctor_login', methods=['GET', 'POST'])
def doctor_login():
    """Doctor login"""
    if current_user.is_authenticated:
        return redirect(url_for('main.index'))
    
    form = DoctorLoginForm()
    if form.validate_on_submit():
        doctor = Doctor.query.filter_by(username=form.username.data).first()
        
        if doctor is None or not doctor.check_password(form.password.data):
            flash('Invalid username or password', 'error')
            return redirect(url_for('auth.doctor_login'))
        
        if not doctor.is_active:
            flash('Your account has been deactivated', 'error')
            return redirect(url_for('auth.doctor_login'))
        
        # For now, we'll use a workaround since Doctor doesn't inherit from UserMixin
        # In a real app, you'd use a unified User model
        flash(f'Welcome, Dr. {doctor.name}!', 'success')
        return redirect(url_for('main.index'))
    
    return render_template('auth/doctor_login.hbs', form=form)


@bp.route('/logout')
@login_required
def logout():
    """Logout user"""
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('main.index'))


def url_has_allowed_host_and_scheme(url, allowed_hosts=None):
    """Check if URL is safe for redirect"""
    from urllib.parse import urlparse
    if allowed_hosts is None:
        allowed_hosts = {request.host}
    url_info = urlparse(url)
    return not url_info.netloc or url_info.netloc in allowed_hosts
