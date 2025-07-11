from flask import g, request, current_app
from functools import wraps
import threading
from sqlalchemy import create_engine
from sqlalchemy.orm import scoped_session, sessionmaker
import os

class Institution:
    def __init__(self, id, name, domain, config):
        self.id = id
        self.name = name
        self.domain = domain
        self.config = config
        self.db_uri = config.get('database_uri')
        self._db_session = None
        self._engine = None

    @property
    def db_session(self):
        if not self._db_session:
            self._engine = create_engine(self.db_uri)
            session_factory = sessionmaker(bind=self._engine)
            self._db_session = scoped_session(session_factory)
        return self._db_session()

    def close_db(self):
        if self._db_session:
            self._db_session.remove()

class TenantManager:
    def __init__(self):
        self.institutions = {}
        self.domain_mapping = {}
        self._local = threading.local()

    def register_institution(self, institution):
        """Register a new institution"""
        self.institutions[institution.id] = institution
        self.domain_mapping[institution.domain] = institution.id

    def get_current_institution(self):
        """Get the current institution based on request context"""
        if not hasattr(self._local, 'institution'):
            try:
                domain = request.headers.get('X-Institution-Domain') or \
                        request.host.split(':')[0]
                institution_id = self.domain_mapping.get(domain)
                if institution_id:
                    self._local.institution = self.institutions[institution_id]
                else:
                    self._local.institution = None
            except RuntimeError:
                # Outside request context, use default institution
                institution_id = 'waldorf_main'
                if institution_id in self.institutions:
                    self._local.institution = self.institutions[institution_id]
                else:
                    self._local.institution = None
        return self._local.institution

    def set_current_institution(self, institution):
        """Set the current institution"""
        self._local.institution = institution

    def clear_current_institution(self):
        """Clear the current institution"""
        if hasattr(self._local, 'institution'):
            delattr(self._local, 'institution')

def requires_institution(f):
    """Decorator to require valid institution context"""
    @wraps(f)
    def decorated(*args, **kwargs):
        institution = tenant_manager.get_current_institution()
        if not institution:
            return {
                'error': 'Invalid institution',
                'message': 'No valid institution found for this request'
            }, 400
        return f(*args, **kwargs)
    return decorated

class InstitutionConfig:
    def __init__(self, institution_id):
        self.institution_id = institution_id
        self.config = self._load_config()

    def _load_config(self):
        """Load institution-specific configuration"""
        # This could be loaded from a database or configuration file
        return {
            'waldorf_main': {
                'name': 'Waldorf University Main Campus',
                'domain': 'waldorf.edu',
                'database_uri': os.getenv('WALDORF_MAIN_DB_URI'),
                'features': ['sso', 'analytics', 'library'],
                'theme': 'default',
                'admin_roles': ['super_admin', 'campus_admin']
            },
            'waldorf_online': {
                'name': 'Waldorf Online Campus',
                'domain': 'online.waldorf.edu',
                'database_uri': os.getenv('WALDORF_ONLINE_DB_URI'),
                'features': ['sso', 'analytics', 'virtual_classroom'],
                'theme': 'modern',
                'admin_roles': ['online_admin']
            }
        }.get(self.institution_id, {})

    def get(self, key, default=None):
        """Get configuration value"""
        return self.config.get(key, default)

    def update(self, key, value):
        """Update configuration value"""
        self.config[key] = value
        self._save_config()

    def _save_config(self):
        """Save configuration changes"""
        # Implement saving to persistent storage
        pass

class InstitutionMiddleware:
    def __init__(self, app):
        self.app = app

    def __call__(self, environ, start_response):
        # Set up institution context before each request
        domain = environ.get('HTTP_X_INSTITUTION_DOMAIN') or \
                environ.get('HTTP_HOST', '').split(':')[0]
        
        institution_id = tenant_manager.domain_mapping.get(domain)
        if institution_id:
            institution = tenant_manager.institutions[institution_id]
            tenant_manager.set_current_institution(institution)
        
        def custom_start_response(status, headers, exc_info=None):
            # Clean up institution context after request
            tenant_manager.clear_current_institution()
            return start_response(status, headers, exc_info)
        
        return self.app(environ, custom_start_response)

# Initialize tenant manager
tenant_manager = TenantManager()

def init_multi_tenant(app):
    """Initialize multi-tenant support"""
    # Register institutions
    for inst_id in ['waldorf_main', 'waldorf_online']:
        config = InstitutionConfig(inst_id)
        if config.config:  # Only register if config exists
            institution = Institution(
                id=inst_id,
                name=config.get('name'),
                domain=config.get('domain'),
                config=config.config
            )
            tenant_manager.register_institution(institution)
    
    # Add middleware
    app.wsgi_app = InstitutionMiddleware(app.wsgi_app)
    
    # Add teardown function
    @app.teardown_appcontext
    def shutdown_institution(exception=None):
        institution = tenant_manager.get_current_institution()
        if institution:
            institution.close_db()
        tenant_manager.clear_current_institution() 