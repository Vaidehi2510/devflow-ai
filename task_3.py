import os
import secrets
import hmac
from functools import wraps
from datetime import datetime, timedelta
from dotenv import load_dotenv
from flask import Flask, request, jsonify, session, redirect, url_for, render_template_string
from flask_wtf.csrf import CSRFProtect
from markupsafe import escape

load_dotenv()

app = Flask(__name__)

# Require SECRET_KEY to be set via environment variable
secret_key = os.getenv("SECRET_KEY")
if not secret_key:
    raise ValueError("SECRET_KEY environment variable must be set")
app.secret_key = secret_key

# Require AUTH_USERNAME and AUTH_PASSWORD to be set via environment variables
auth_username = os.getenv("AUTH_USERNAME")
auth_password = os.getenv("AUTH_PASSWORD")
if not auth_username or not auth_password:
    raise ValueError("AUTH_USERNAME and AUTH_PASSWORD environment variables must be set")

VALID_CREDENTIALS = {
    "username": auth_username,
    "password": auth_password,
}

SESSION_TIMEOUT_MINUTES = 30

csrf = CSRFProtect(app)


class AuthState:
    """Manages application authentication state."""
    
    def __init__(self):
        self.authenticated_users = {}
    
    def login(self, username: str, password: str) -> bool:
        """Authenticate user and create session."""
        if username == VALID_CREDENTIALS["username"] and hmac.compare_digest(password, VALID_CREDENTIALS["password"]):
            session_id = secrets.token_urlsafe(32)
            self.authenticated_users[session_id] = {
                "username": username,
                "login_time": datetime.utcnow(),
                "last_activity": datetime.utcnow(),
            }
            session["auth_token"] = session_id
            session["username"] = username
            return True
        return False
    
    def logout(self, session_id: str) -> None:
        """Remove user session."""
        if session_id in self.authenticated_users:
            del self.authenticated_users[session_id]
    
    def is_authenticated(self, session_id: str) -> bool:
        """Check if session is valid and not expired."""
        if session_id not in self.authenticated_users:
            return False
        
        user_session = self.authenticated_users[session_id]
        login_time = user_session["login_time"]
        timeout = timedelta(minutes=SESSION_TIMEOUT_MINUTES)
        
        if datetime.utcnow() - login_time > timeout:
            self.logout(session_id)
            return False
        
        user_session["last_activity"] = datetime.utcnow()
        return True
    
    def get_user_info(self, session_id: str) -> dict:
        """Get authenticated user information."""
        if self.is_authenticated(session_id):
            return self.authenticated_users[session_id]
        return None


auth_state = AuthState()


def require_auth(f):
    """Decorator to require authentication for routes."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        auth_token = session.get("auth_token")
        if not auth_token or not auth_state.is_authenticated(auth_token):
            return redirect(url_for("login_page"))
        return f(*args, **kwargs)
    return decorated_function


@app.route("/")
def dashboard():
    """Dashboard - requires authentication."""
    auth_token = session.get("auth_token")
    if auth_token and auth_state.is_authenticated(auth_token):
        username = escape(session.get("username", "unknown"))
        html_template = """
        <!DOCTYPE html>
        <html>
        <head>
            <title>DevFlow Dashboard</title>
            <style>
                body { font-family: Arial, sans-serif; margin: 20px; }
                .navbar { display: flex; justify-content: space-between; align-items: center; }
                .navbar h1 { margin: 0; }
                .logout-btn { padding: 10px 20px