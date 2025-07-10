from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from config import config

# Initialize extensions
db = SQLAlchemy()
login_manager = LoginManager()

def create_app(config_name='default'):
    """Create Flask application."""
    app = Flask(__name__)
    
    # Load configuration
    app.config.from_object(config[config_name])
    config[config_name].init_app(app) if hasattr(config[config_name], 'init_app') else None
    
    # Initialize extensions
    db.init_app(app)
    login_manager.init_app(app)
    
    # Import and register blueprints
    from .student_routes import bp as student_bp
    from .faculty_routes import bp as faculty_bp
    from .course_routes import bp as course_bp
    from .finance_routes import bp as finance_bp
    from .library_routes import bp as library_bp
    from .admin_routes import bp as admin_bp
    from .api_routes import bp as api_bp
    
    app.register_blueprint(student_bp)
    app.register_blueprint(faculty_bp)
    app.register_blueprint(course_bp)
    app.register_blueprint(finance_bp)
    app.register_blueprint(library_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(api_bp)
    
    # Initialize database
    with app.app_context():
        db.create_all()
    
    return app 