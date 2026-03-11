from flask import render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from app.models import Doctor, Drug, User, Appointment, db
from app.forms import SearchForm, AppointmentForm, EditProfileForm
from app.main import bp

@bp.route('/')
@bp.route('/index')
def index():
    """Home page"""
    doctors = Doctor.query.filter_by(is_active=True).all()
    return render_template('index.html', doctors=doctors, title='Home')


@bp.route('/search', methods=['GET', 'POST'])
def search():
    """Search functionality"""
    form = SearchForm()
    results = []
    
    if form.validate_on_submit():
        query = form.query.data
        search_type = form.search_type.data
        
        if search_type == 'doctor':
            results = Doctor.query.filter(
                (Doctor.name.ilike(f'%{query}%')) |
                (Doctor.specialist.ilike(f'%{query}%'))
            ).all()
        elif search_type == 'drug':
            results = Drug.query.filter(
                (Drug.name.ilike(f'%{query}%')) |
                (Drug.generic_name.ilike(f'%{query}%'))
            ).all()
        elif search_type == 'patient' and current_user.is_authenticated:
            results = User.query.filter(
                User.name.ilike(f'%{query}%')
            ).all()
    
    return render_template('search.html', form=form, results=results, title='Search')


@bp.route('/doctor/<int:doctor_id>')
def doctor_detail(doctor_id):
    """Doctor detail page"""
    doctor = Doctor.query.get_or_404(doctor_id)
    return render_template('doctor_detail.html', doctor=doctor, title=f'Dr. {doctor.name}')


@bp.route('/drug/<int:drug_id>')
def drug_detail(drug_id):
    """Drug detail page"""
    drug = Drug.query.get_or_404(drug_id)
    return render_template('drug_detail.html', drug=drug, title=drug.name)


@bp.route('/profile/<username>')
def profile(username):
    """User profile page"""
    user = User.query.filter_by(username=username).first_or_404()
    page = request.args.get('page', 1, type=int)
    
    # Get user's appointments
    appointments = Appointment.query.filter_by(user_id=user.id).paginate(
        page=page, per_page=10, error_out=False
    )
    
    return render_template('profile.html', user=user, appointments=appointments, title=f'{user.name}\'s Profile')


@bp.route('/edit_profile', methods=['GET', 'POST'])
@login_required
def edit_profile():
    """Edit user profile"""
    form = EditProfileForm(current_user.username, current_user.email)
    
    if form.validate_on_submit():
        current_user.name = form.name.data
        current_user.email = form.email.data
        current_user.phone = form.phone.data
        current_user.address = form.address.data
        
        db.session.commit()
        flash('Your changes have been saved.', 'success')
        return redirect(url_for('main.profile', username=current_user.username))
    
    elif request.method == 'GET':
        form.name.data = current_user.name
        form.email.data = current_user.email
        form.phone.data = current_user.phone
        form.address.data = current_user.address
    
    return render_template('edit_profile.html', form=form, title='Edit Profile')


@bp.route('/appointment', methods=['GET', 'POST'])
@login_required
def book_appointment():
    """Book appointment"""
    form = AppointmentForm()
    form.doctor_id.choices = [(d.id, d.name) for d in Doctor.query.filter_by(is_active=True).all()]
    
    if form.validate_on_submit():
        from datetime import datetime
        appointment = Appointment(
            user_id=current_user.id,
            doctor_id=form.doctor_id.data,
            appointment_date=datetime.fromisoformat(form.appointment_date.data),
            reason=form.reason.data,
            status='scheduled'
        )
        
        db.session.add(appointment)
        db.session.commit()
        
        flash('Appointment booked successfully!', 'success')
        return redirect(url_for('main.profile', username=current_user.username))
    
    return render_template('book_appointment.html', form=form, title='Book Appointment')


@bp.route('/appointments')
@login_required
def appointments():
    """View user's appointments"""
    page = request.args.get('page', 1, type=int)
    
    appointments = Appointment.query.filter_by(user_id=current_user.id).paginate(
        page=page, per_page=10, error_out=False
    )
    
    return render_template('appointments.html', appointments=appointments, title='My Appointments')
