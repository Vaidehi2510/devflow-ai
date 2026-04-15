import jwt
import os
import json
import re
from datetime import datetime, timedelta
from functools import wraps
from flask import Flask, request, jsonify, Response
from dotenv import load_dotenv
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
import bcrypt

load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('JWT_SECRET')
if not app.config['SECRET_KEY']:
    raise ValueError("JWT_SECRET environment variable must be set")
app.config['JWT_ALGORITHM'] = 'HS256'
app.config['JWT_EXPIRATION_HOURS'] = 24
app.config['SESSION_COOKIE_SECURE'] = True
app.config['SESSION_COOKIE_HTTPONLY'] = True
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'

limiter = Limiter(app=app, key_func=get_remote_address)

# Token blacklist backed by Redis in production (placeholder for database/Redis integration)
token_blacklist = set()


def validate_email(email: str) -> bool:
    """Validate email format."""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def get_user_from_db(email: str) -> dict:
    """Retrieve user from database by email."""
    # Placeholder for database lookup
    # In production, query your database
    users_db = {
        'admin@example.com': {
            'id': 'user_123',
            'email': 'admin@example.com',
            'password_hash': bcrypt.hashpw(b'SecurePassword123!', bcrypt.gensalt()).decode()
        }
    }
    return users_db.get(email)


def verify_password(password: str, password_hash: str) -> bool:
    """Verify password against hash."""
    return bcrypt.checkpw(password.encode(), password_hash.encode())


def generate_token(user_id: str, email: str) -> str:
    """Generate a JWT token for authenticated user."""
    payload = {
        'user_id': user_id,
        'email': email,
        'iat': datetime.utcnow(),
        'exp': datetime.utcnow() + timedelta(hours=app.config['JWT_EXPIRATION_HOURS'])
    }
    token = jwt.encode(payload, app.config['SECRET_KEY'], algorithm=app.config['JWT_ALGORITHM'])
    return token


def verify_token(token: str) -> dict:
    """Verify JWT token and return payload."""
    try:
        if token in token_blacklist:
            return None
        payload = jwt.decode(token, app.config['SECRET_KEY'], algorithms=[app.config['JWT_ALGORITHM']])
        return payload
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None


def extract_token_from_header(request_obj) -> str:
    """Extract JWT token from Authorization header."""
    auth_header = request_obj.headers.get('Authorization', '')
    if auth_header.startswith('Bearer '):
        return auth_header[7:]
    return None


def token_required(f):
    """Decorator to protect routes - requires valid JWT token."""
    @wraps(f)
    def decorated(*args, **kwargs):
        token = extract_token_from_header(request)
        
        if not token:
            return jsonify({'error': 'Missing authentication token'}), 401
        
        payload = verify_token(token)
        if not payload:
            return jsonify({'error': 'Invalid or expired token'}), 401
        
        request.user = payload
        return f(*args, **kwargs)
    
    return decorated


def admin_required(f):
    """Decorator to protect routes - requires admin role."""
    @wraps(f)
    def decorated(*args, **kwargs):
        token = extract_token_from_