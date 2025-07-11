from flask import Blueprint, redirect, url_for, flash
from flask_login import current_user

# Placeholder SSO blueprint – real SSO disabled
sso_bp = Blueprint('sso', __name__)

@sso_bp.route('/sso/login')
def sso_login():
    if current_user.is_authenticated:
        return redirect(url_for(f'{current_user.user_type}_dashboard'))
    flash('Single Sign-On (SSO) is not enabled on this server.', 'warning')
    return redirect(url_for('home'))

@sso_bp.route('/sso/callback')
def sso_callback():
    flash('Single Sign-On (SSO) is not enabled on this server.', 'warning')
    return redirect(url_for('home')) 