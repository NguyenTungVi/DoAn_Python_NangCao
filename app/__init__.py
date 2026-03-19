from flask import Flask
from flask_session import Session
from flask_login import LoginManager
from config import config
from app.models import db, User

def create_app(config_name='development'):
    """Application Factory Pattern"""
    
    app = Flask(__name__)
    
    # Load config
    app.config.from_object(config[config_name])
    
    # Init DB
    db.init_app(app)
    
    # Session
    Session(app)
    
    # Login
    login_manager = LoginManager()
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'
    login_manager.login_message = 'Please log in to access this page.'
    
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    
    # Error handlers
    @app.errorhandler(404)
    def not_found_error(error):
        return {'error': 'Not found'}, 404
    
    @app.errorhandler(500)
    def internal_error(error):
        db.session.rollback()
        return {'error': 'Internal server error'}, 500
    
    # Blueprints
    from app.auth import bp as auth_bp
    app.register_blueprint(auth_bp, url_prefix='/auth')
    
    from app.main import bp as main_bp
    app.register_blueprint(main_bp)
    
    return app