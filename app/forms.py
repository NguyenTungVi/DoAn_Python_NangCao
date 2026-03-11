from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField, TextAreaField, SelectField
from wtforms.validators import DataRequired, Email, EqualTo, Length, ValidationError, Optional
from app.models import User, Doctor

class LoginForm(FlaskForm):
    """Patient/User login form"""
    username = StringField('Username', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
    remember_me = BooleanField('Remember Me')
    submit = SubmitField('Sign In')


class DoctorLoginForm(FlaskForm):
    """Doctor login form"""
    username = StringField('Username', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
    remember_me = BooleanField('Remember Me')
    submit = SubmitField('Sign In')


class RegistrationForm(FlaskForm):
    """User registration form"""
    username = StringField('Username', validators=[
        DataRequired(),
        Length(min=3, max=64)
    ])
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[
        DataRequired(),
        Length(min=6, message='Password must be at least 6 characters')
    ])
    password2 = PasswordField('Repeat Password', validators=[
        DataRequired(),
        EqualTo('password', message='Passwords must match')
    ])
    name = StringField('Full Name')
    phone = StringField('Phone Number')
    submit = SubmitField('Register')
    
    def validate_username(self, username):
        """Check if username already exists"""
        user = User.query.filter_by(username=username.data).first()
        if user is not None:
            raise ValidationError('Username already taken. Please choose a different one.')
    
    def validate_email(self, email):
        """Check if email already exists"""
        user = User.query.filter_by(email=email.data).first()
        if user is not None:
            raise ValidationError('Email already registered. Please use a different one.')


class EditProfileForm(FlaskForm):
    """Edit user profile form"""
    name = StringField('Full Name', validators=[Length(min=0, max=120)])
    email = StringField('Email', validators=[Email(), Optional()])
    phone = StringField('Phone Number', validators=[Length(min=0, max=20)])
    address = StringField('Address', validators=[Length(min=0, max=200)])
    submit = SubmitField('Save Changes')
    
    def __init__(self, original_username, original_email, *args, **kwargs):
        super(EditProfileForm, self).__init__(*args, **kwargs)
        self.original_username = original_username
        self.original_email = original_email
    
    def validate_email(self, email):
        """Check if email is unique"""
        if email.data != self.original_email:
            user = User.query.filter_by(email=email.data).first()
            if user is not None:
                raise ValidationError('Email already in use. Please use a different one.')


class AppointmentForm(FlaskForm):
    """Book appointment form"""
    doctor_id = SelectField('Select Doctor', coerce=int, validators=[DataRequired()])
    appointment_date = StringField('Appointment Date & Time', validators=[DataRequired()])
    reason = TextAreaField('Reason for Visit', validators=[Length(min=0, max=500)])
    submit = SubmitField('Book Appointment')


class SearchForm(FlaskForm):
    """Search form"""
    query = StringField('Search', validators=[DataRequired()])
    search_type = SelectField('Search Type', choices=[
        ('doctor', 'Search Doctors'),
        ('drug', 'Search Drugs'),
        ('patient', 'Search Patients')
    ])
    submit = SubmitField('Search')


class DoctorRegistrationForm(FlaskForm):
    """Doctor registration form"""
    username = StringField('Username', validators=[
        DataRequired(),
        Length(min=3, max=64)
    ])
    name = StringField('Full Name', validators=[DataRequired()])
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[
        DataRequired(),
        Length(min=6)
    ])
    password2 = PasswordField('Repeat Password', validators=[
        DataRequired(),
        EqualTo('password')
    ])
    specialist = StringField('Specialist Area', validators=[Length(min=0, max=120)])
    phone = StringField('Phone Number')
    submit = SubmitField('Register as Doctor')
    
    def validate_username(self, username):
        """Check if username exists"""
        doctor = Doctor.query.filter_by(username=username.data).first()
        if doctor is not None:
            raise ValidationError('Username already taken.')
    
    def validate_email(self, email):
        """Check if email exists"""
        doctor = Doctor.query.filter_by(email=email.data).first()
        if doctor is not None:
            raise ValidationError('Email already registered.')
