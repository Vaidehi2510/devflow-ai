```python
import anthropic
from flask import Flask, render_template, request, redirect, url_for, session
from flask_wtf import FlaskForm
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from wtforms import StringField, PasswordField
from wtforms.validators import DataRequired, Length
from werkzeug.security import check_password_hash, generate_password_hash
import os
import html

def configure_login_button_routing():
    """
    Configure login button routing by using Claude AI to generate 
    appropriate navigation code and routing configuration.
    """
    client = anthropic.Anthropic()
    
    prompt = """
    I need to configure a login button routing system for a web application.
    Please provide:
    1. A complete Python/Flask example that sets up a login button click handler
    2. The routing configuration for the login page
    3. Ensure proper navigation path configuration
    4. Include error handling and smooth navigation
    
    Focus on:
    - Setting up a basic Flask application
    - Creating a login button with proper click handler
    - Configuring the routing path to '/login'
    - Ensuring smooth navigation with proper redirects
    - Adding session management basics
    """
    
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
    
    response_text = message.content[0].text
    print("Login Button Routing Configuration")
    print("=" * 50)
    print(response_text)
    print("\n" + "=" * 50)
    
    flask_app_code = """
from flask import Flask, render_template, request, redirect, url_for, session
from flask_wtf import FlaskForm
from flask_wtf.csrf import CSRFProtect
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from wtforms import StringField, PasswordField
from wtforms.validators import DataRequired, Length, Regexp
from werkzeug.security import check_password_hash
from functools import wraps
import os
import html

app = Flask(__name__)

if not os.environ.get('SECRET_KEY'):
    raise RuntimeError('SECRET_KEY environment variable must be set in production')
app.secret_key = os.environ.get('SECRET_KEY')

app.config['SESSION_COOKIE_SECURE'] = True
app.config['SESSION_COOKIE_HTTPONLY'] = True
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'

csrf = CSRFProtect(app)
limiter = Limiter(
    app=app,
    key_func=get_remote_address,
    default_limits=["200 per day", "50 per hour"]
)

VALID_USERS = {
    'demo': generate_password_hash('password')
}

class LoginForm(FlaskForm):
    username = StringField('Username', validators=[
        DataRequired(),
        Length(min=1, max=80),
        Regexp('^[a-zA-Z0-9_-]+$', message='Username must contain only alphanumeric characters, underscores, and hyphens')
    ])
    password = PasswordField('Password', validators=[
        DataRequired(),
        Length(min=1, max=128)
    ])

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

@app.route('/')
def index():
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Home</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 50px; }
            .login-button { 
                padding: 10px 20px; 
                font-size: 16px; 
                background-color: #007bff;
                color