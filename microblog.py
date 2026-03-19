#!/usr/bin/env python
"""Entry point for the Clinic Management application"""

import os
from app import create_app
from app.models import db, User, Doctor, Appointment, Drug, Record, Service

app = create_app(os.getenv('FLASK_ENV', 'development'))

@app.shell_context_processor
def make_shell_context():
    """Make models available in flask shell"""
    return {
        'db': db,
        'User': User,
        'Doctor': Doctor,
        'Appointment': Appointment,
        'Drug': Drug,
        'Record': Record,
        'Service': Service
    }

@app.cli.command("init-db")
def init_db():
    """Initialize the database"""
    db.create_all()
    print('Database initialized.')

@app.cli.command("drop-db")
def drop_db():
    """Drop all database tables"""
    if input('Are you sure? (y/n) ').lower() == 'y':
        db.drop_all()
        print('Database dropped.')

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)