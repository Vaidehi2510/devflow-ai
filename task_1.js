import sqlite3
import hashlib
import secrets
import base64
import re
from datetime import datetime
from pathlib import Path

class Database:
  def __init__(self, db_path='app.db'):
    self.db_path = db_path
    self.init_db()

  def get_connection(self):
    conn = sqlite3.connect(self.db_path)
    conn.row_factory = sqlite3.Row
    return conn

  def init_db(self):
    conn = self.get_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
      CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL UNIQUE,
        email TEXT NOT NULL UNIQUE,
        password_hash TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        is_active BOOLEAN DEFAULT 1
      )
    ''')
    
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_username ON users(username)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_email ON users(email)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_created_at ON users(created_at)')
    
    conn.commit()
    conn.close()

class User:
  def __init__(self, username, email, password):
    if not self._validate_username(username):
      raise ValueError("Username must be 3-50 characters long and alphanumeric with underscores")
    if not self._validate_email(email):
      raise ValueError("Invalid email format")
    if not self._validate_password(password):
      raise ValueError("Password must be at least 8 characters long")
    
    self.username = username
    self.email = email
    self.password_hash = self._hash_password(password)
    self.created_at = datetime.now().isoformat()
    self.updated_at = datetime.now().isoformat()
    self.id = None

  @staticmethod
  def _validate_username(username):
    if not isinstance(username, str) or len(username) < 3 or len(username) > 50:
      return False
    return re.match(r'^[a-zA-Z0-9_]+$', username) is not None

  @staticmethod
  def _validate_email(email):
    if not isinstance(email, str):
      return False
    email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(email_pattern, email) is not None

  @staticmethod
  def _validate_password(password):
    if not isinstance(password, str) or len(password) < 8:
      return False
    return True

  @staticmethod
  def _hash_password(password):
    salt = secrets.token_bytes(32)
    salt_b64 = base64.b64encode(salt).decode('utf-8')
    pwd_hash = hashlib.pbkdf2_hmac(
      'sha256',
      password.encode(),
      salt,
      100000
    ).hex()
    return f"{salt_b64}${pwd_hash}"

  @staticmethod
  def verify_password(stored_hash, password):
    parts = stored_hash.split('$')
    if len(parts) != 2:
      return False
    
    salt_b64 = parts[0]
    try:
      salt = base64.b64decode(salt_b64)
    except Exception:
      return False
    
    pwd_hash = hashlib.pbkdf2_hmac(
      'sha256',
      password.encode(),
      salt,
      100000
    ).hex()
    return stored_hash == f"{salt_b64}${pwd_hash}"

  @staticmethod
  def __from_row(row):
    user = User.__new__(User)
    user.id = row['id']
    user.username = row['username']
    user.email = row['email']
    user.password_hash = row['password_hash']
    user