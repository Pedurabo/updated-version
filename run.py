import os
import click
from app import app
from config import config

@click.group()
def cli():
    """Waldorf University Management System CLI"""
    pass

@cli.command()
@click.option('--env', default='development', help='Environment to run in (development/production/testing)')
@click.option('--host', default='0.0.0.0', help='Host to bind to')
@click.option('--port', default=5000, help='Port to bind to')
def run(env, host, port):
    """Run the application"""
    click.echo(f'Starting server in {env} mode...')
    
    # Set environment
    os.environ['FLASK_ENV'] = env
    app.config.from_object(config[env])
    
    if env == 'production':
        click.echo('⚠️ Running in production mode - use a production WSGI server!')
        click.echo('Recommended: gunicorn -c gunicorn_config.py wsgi:app')
        return
    
    # Development server
    click.echo(f'🚀 Server running on http://{host}:{port}')
    app.run(host=host, port=port, debug=env=='development')

@cli.command()
def init_db():
    """Initialize the database"""
    click.echo('Initializing database...')
    from init_database import init_db
    init_db()
    click.echo('✅ Database initialized successfully!')

@cli.command()
def test():
    """Run tests"""
    import pytest
    pytest.main(['tests'])

@cli.command()
def shell():
    """Run a Python shell in the app context"""
    import code
    from flask.globals import _app_ctx_stack
    app.app_context().push()
    context = dict(app=app, db=db)
    click.echo(f'Python {sys.version} on {sys.platform}')
    click.echo(f'App: {app.name} [{app.env}]')
    code.interact(local=context)

if __name__ == '__main__':
    cli() 