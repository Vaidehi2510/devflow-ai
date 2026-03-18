```python
from flask import Flask, render_template, redirect, url_for, request
from flask_cors import CORS
from flask_wtf import FlaskForm
from flask_wtf.csrf import CSRFProtect
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Length
import re

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'
app.config['WTF_CSRF_ENABLED'] = True

CORS(app, resources={r'/api/*': {'origins': ['https://trusted-domain.com']}})
csrf = CSRFProtect(app)

class LoginForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired(), Length(min=3, max=50)])
    password = PasswordField('Password', validators=[DataRequired(), Length(min=6, max=100)])
    submit = SubmitField('Login')

def validate_input(value, field_type='username'):
    """Validate and sanitize user input."""
    if field_type == 'username':
        if not re.match(r'^[a-zA-Z0-9_.-]+$', value):
            return False
    return True

@app.route('/')
def home():
    """Render the home page with a login button."""
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Home Page</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                display: flex;
                justify-content: center;
                align-items: center;
                height: 100vh;
                margin: 0;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            }
            .container {
                text-align: center;
                background: white;
                padding: 40px;
                border-radius: 10px;
                box-shadow: 0 10px 25px rgba(0, 0, 0, 0.2);
            }
            h1 {
                color: #333;
                margin: 0 0 20px 0;
            }
            p {
                color: #666;
                margin-bottom: 30px;
            }
            button {
                background-color: #667eea;
                color: white;
                padding: 12px 30px;
                font-size: 16px;
                border: none;
                border-radius: 5px;
                cursor: pointer;
                transition: background-color 0.3s;
            }
            button:hover {
                background-color: #764ba2;
            }
            button:active {
                transform: scale(0.98);
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Welcome to Our Application</h1>
            <p>Click the button below to proceed to the login page.</p>
            <button onclick="navigateToLogin()">Go to Login</button>
        </div>
        <script>
            function navigateToLogin() {
                window.location.href = "/login";
            }
        </script>
    </body>
    </html>
    '''

@app.route('/login', methods=['GET', 'POST'])
def login():
    """Render and handle the login page."""
    form = LoginForm()
    error_message = None
    
    if form.validate_on_submit():
        username = form.username.data
        password = form.password.data
        
        if not validate_input(username, 'username'):
            error_message = 'Invalid username format'
        else:
            error_message = 'Login successful'
    
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Login Page</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                display: flex;
                justify-content: center;
                align-items: center;
                height: 100vh;
                margin: 0;
                background: linear-