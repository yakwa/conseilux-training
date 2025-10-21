from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_bcrypt import Bcrypt
from flask_migrate import Migrate
from config import config

db = SQLAlchemy()
bcrypt = Bcrypt()
login_manager = LoginManager()
login_manager.login_view = 'auth.login'
login_manager.login_message_category = 'info'

def create_app(config_name='default'):
    app = Flask(__name__)
    app.config.from_object(config[config_name])
    
    # Set max upload size for videos (500MB)
    app.config['MAX_CONTENT_LENGTH'] = 500 * 1024 * 1024
    
    # Initialize extensions
    db.init_app(app)
    bcrypt.init_app(app)
    login_manager.init_app(app)
    migrate = Migrate(app, db)
    
    # Register blueprints
    from app.main import bp as main_bp
    from app.auth import bp as auth_bp
    from app.admin import bp as admin_bp
    from app.courses import bp as courses_bp
    from app.payments import bp as payments_bp
    
    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(admin_bp, url_prefix='/admin')
    app.register_blueprint(courses_bp, url_prefix='/courses')
    app.register_blueprint(payments_bp, url_prefix='/payment')
    
    # Global context (e.g., categories in navbar)
    from app.models import Category
    @app.context_processor
    def inject_globals():
        try:
            cats = Category.query.order_by(Category.name).all()
        except Exception:
            cats = []
        return dict(nav_categories=cats)
    
    # Create database tables
    with app.app_context():
        db.create_all()
    
    return app
