```python
import anthropic
import os
import re
from flask import Flask, render_template, request, redirect, url_for, session, jsonify, escape
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps
from datetime import datetime, timedelta
from flask_wtf.csrf import CSRFProtect

def get_login_implementation():
    """Generate a login button implementation with authentication flow using Claude."""
    
    client = anthropic.Anthropic()
    
    prompt = """Generate a complete Python/Flask application with a login button that connects to an authentication flow. 
    Include:
    1. A Flask app with HTML templates
    2. A login page template
    3. A login form with authentication
    4. Proper routing for login redirect
    5. Session management
    6. A main page with a login button that navigates to the login page
    7. Basic error handling
    
    Provide complete, working code that can be run directly."""
    
    message = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=2048,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )
    
    return message.content[0].text


def create_login_app():
    """Create a Flask-based login application with authentication flow."""
    
    code = '''
from flask import Flask, render_template, request, redirect, url_for, session, jsonify, escape
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps
from datetime import datetime, timedelta
from flask_wtf.csrf import CSRFProtect
import os
import re

app = Flask(__name__)

# Require SECRET_KEY to be set in environment
secret_key = os.environ.get("SECRET_KEY")
if not secret_key:
    raise ValueError("SECRET_KEY environment variable must be set")
app.secret_key = secret_key

app.config['SESSION_COOKIE_HTTPONLY'] = True
app.config['SESSION_COOKIE_SECURE'] = True
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'
app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(days=7)
app.config['WTF_CSRF_ENABLED'] = True

csrf = CSRFProtect(app)

def get_users_db():
    """Load user credentials from environment or secure storage."""
    users = {}
    user_env = os.environ.get("APP_USERS", "")
    if user_env:
        for user_pair in user_env.split(";"):
            if ":" in user_pair:
                email, password = user_pair.split(":", 1)
                users[email.strip()] = generate_password_hash(password.strip())
    return users

users_db = get_users_db()

def validate_email(email):
    """Validate email format."""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validate_password(password):
    """Validate password length."""
    return len(password) >= 8

def login_required(f):
    """Decorator to require login for certain routes."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

@app.route('/')
def index():
    """Main page with login button."""
    if 'user_id' in session:
        user_display = escape(session['user_id'])
        return f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Home - Logged In</title>
            <style>
                body {{ font-family: Arial, sans-serif; margin: 40px; }}
                .navbar {{ background: #333; padding: 10px; margin-bottom: 20px;