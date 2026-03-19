from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

db = SQLAlchemy()


class User(UserMixin, db.Model):
    """User model with authentication"""
    __tablename__ = 'user'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True, nullable=False, index=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(256))

    name = db.Column(db.String(120))
    dob = db.Column(db.Date)
    gender = db.Column(db.String(10))
    phone = db.Column(db.String(20))
    address = db.Column(db.String(200))

    role = db.Column(db.String(20), default='patient')  # patient, doctor, admin

    is_active = db.Column(db.Boolean, default=True)
    last_seen = db.Column(db.DateTime, default=datetime.utcnow)

    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime,
                           default=datetime.utcnow,
                           onupdate=datetime.utcnow)

    # Relationships
    appointments = db.relationship(
        'Appointment',
        backref='user',
        lazy=True,
        foreign_keys='Appointment.user_id'
    )

    records = db.relationship('Record', backref='user', lazy=True)

    def set_password(self, password):
        """Hash password"""
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        """Verify password"""
        return check_password_hash(self.password_hash, password)

    def is_admin(self):
        return self.role == "admin"

    def __repr__(self):
        return f'<User {self.username}>'


class Doctor(db.Model):
    """Doctor model"""
    __tablename__ = 'doctor'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True, nullable=False, index=True)
    name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)

    phone = db.Column(db.String(20))
    specialist = db.Column(db.String(120))
    title = db.Column(db.String(50))
    bio = db.Column(db.Text)
    gender = db.Column(db.String(10))

    password_hash = db.Column(db.String(256))
    is_active = db.Column(db.Boolean, default=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    appointments = db.relationship(
        'Appointment',
        backref='doctor',
        lazy=True,
        foreign_keys='Appointment.doctor_id'
    )

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f'<Doctor {self.name}>'


class Appointment(db.Model):
    """Appointment model"""
    __tablename__ = 'appointment'

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(db.Integer,
                        db.ForeignKey('user.id'),
                        nullable=False,
                        index=True)

    doctor_id = db.Column(db.Integer,
                          db.ForeignKey('doctor.id'),
                          nullable=False,
                          index=True)

    appointment_date = db.Column(db.DateTime,
                                 nullable=False,
                                 index=True)

    reason = db.Column(db.Text)
    status = db.Column(db.String(20),
                       default='scheduled')  # scheduled, completed, cancelled
    notes = db.Column(db.Text)

    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime,
                           default=datetime.utcnow,
                           onupdate=datetime.utcnow)

    def __repr__(self):
        return f'<Appointment {self.id}>'


class Drug(db.Model):
    """Drug model"""
    __tablename__ = 'drug'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False, index=True)

    generic_name = db.Column(db.String(255))
    description = db.Column(db.Text)

    unit = db.Column(db.String(50))
    price = db.Column(db.Float)

    stock = db.Column(db.Integer, default=0)

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Drug {self.name}>'


class Record(db.Model):
    """Medical record model"""
    __tablename__ = 'record'

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(db.Integer,
                        db.ForeignKey('user.id'),
                        nullable=False,
                        index=True)

    visit_date = db.Column(db.DateTime, default=datetime.utcnow)

    diagnosis = db.Column(db.Text)
    treatment = db.Column(db.Text)
    notes = db.Column(db.Text)

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Record {self.id}>'


class Service(db.Model):
    """Service model"""
    __tablename__ = 'service'

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(255), nullable=False)    
    description = db.Column(db.Text)

    price = db.Column(db.Float)

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Service {self.name}>'