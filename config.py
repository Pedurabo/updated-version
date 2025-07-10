import os
from datetime import timedelta

class Config:
    """Base configuration"""
    # Flask
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
    
    # Database
    SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URL', 'sqlite:///waldorf_university.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # SSO Configuration
    GOOGLE_CLIENT_ID = os.getenv('GOOGLE_CLIENT_ID')
    GOOGLE_CLIENT_SECRET = os.getenv('GOOGLE_CLIENT_SECRET')
    
    # Session Configuration
    PERMANENT_SESSION_LIFETIME = timedelta(days=1)
    SESSION_TYPE = 'filesystem'
    
    # Multi-tenant Configuration
    INSTITUTIONS = {
        'waldorf_main': {
            'name': 'Waldorf University Main Campus',
            'domain': 'waldorf.edu',
            'database_uri': os.getenv('WALDORF_MAIN_DB_URI'),
            'features': ['sso', 'analytics', 'library'],
            'theme': 'default'
        },
        'waldorf_online': {
            'name': 'Waldorf Online Campus',
            'domain': 'online.waldorf.edu',
            'database_uri': os.getenv('WALDORF_ONLINE_DB_URI'),
            'features': ['sso', 'analytics', 'virtual_classroom'],
            'theme': 'modern'
        }
    }
    
    # Analytics Configuration
    ML_MODELS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'models')
    ANALYTICS_CACHE_TIMEOUT = 3600  # 1 hour
    
    # API Configuration
    API_TITLE = 'Waldorf University API'
    API_VERSION = '1.0'
    SWAGGER_UI_DOC_EXPANSION = 'list'
    SWAGGER_UI_JSONEDITOR = True
    SWAGGER_UI_OPERATION_ID = True
    
    # Security
    JWT_SECRET_KEY = os.getenv('JWT_SECRET_KEY', 'jwt-secret-key-change-in-production')
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=1)
    JWT_REFRESH_TOKEN_EXPIRES = timedelta(days=30)
    
    # CORS
    CORS_ORIGINS = [
        'http://localhost:5000',
        'https://waldorf.edu',
        'https://online.waldorf.edu'
    ]

class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    TESTING = False
    
    # Enable debug toolbar
    DEBUG_TB_ENABLED = True
    DEBUG_TB_INTERCEPT_REDIRECTS = False
    
    # Mail settings
    MAIL_SERVER = 'smtp.gmail.com'
    MAIL_PORT = 587
    MAIL_USE_TLS = True
    MAIL_USERNAME = os.getenv('MAIL_USERNAME')
    MAIL_PASSWORD = os.getenv('MAIL_PASSWORD')
    
    # File Upload
    UPLOAD_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'uploads')
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size

class TestingConfig(Config):
    """Testing configuration"""
    TESTING = True
    DEBUG = True
    
    # Use SQLite for testing
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'
    
    # Disable CSRF tokens in testing
    WTF_CSRF_ENABLED = False
    
    # Test SSO credentials
    GOOGLE_CLIENT_ID = 'test-client-id'
    GOOGLE_CLIENT_SECRET = 'test-client-secret'

class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    TESTING = False
    
    # Security
    SESSION_COOKIE_SECURE = True
    REMEMBER_COOKIE_SECURE = True
    SESSION_COOKIE_HTTPONLY = True
    REMEMBER_COOKIE_HTTPONLY = True
    
    # SSL
    SSL_REDIRECT = True
    
    # Logging
    LOG_TO_STDOUT = os.getenv('LOG_TO_STDOUT', 'false').lower() in ['true', '1', 't']
    
    @classmethod
    def init_app(cls, app):
        # Log to stdout in production
        if cls.LOG_TO_STDOUT:
            import logging
            stream_handler = logging.StreamHandler()
            stream_handler.setLevel(logging.INFO)
            app.logger.addHandler(stream_handler)

config = {
    'development': DevelopmentConfig,
    'testing': TestingConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
} 