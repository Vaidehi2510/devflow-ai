```javascript
import sqlite3 from 'sqlite3';
import bcrypt from 'bcrypt';
import { randomUUID } from 'crypto';
import rateLimit from 'express-rate-limit';
import logger from './logger';

const db = new sqlite3.Database('./users.db');

// Enable foreign keys
db.run('PRAGMA foreign_keys = ON');

// Graceful shutdown
process.on('SIGINT', () => {
  db.close((err) => {
    if (err) {
      logger.error('Error closing database connection');
    } else {
      logger.info('Database connection closed');
    }
    process.exit(0);
  });
});

// Email validation regex
const EMAIL_REGEX = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

// Password validation function
const validatePassword = (password) => {
  const minLength = 8;
  const hasUppercase = /[A-Z]/.test(password);
  const hasLowercase = /[a-z]/.test(password);
  const hasNumbers = /\d/.test(password);
  const hasSpecialChar = /[!@#$%^&*()_+\-=\[\]{};':"\\|,.<>\/?]/.test(password);

  if (password.length < minLength) {
    return { valid: false, error: 'Password must be at least 8 characters long' };
  }
  if (!hasUppercase) {
    return { valid: false, error: 'Password must contain at least one uppercase letter' };
  }
  if (!hasLowercase) {
    return { valid: false, error: 'Password must contain at least one lowercase letter' };
  }
  if (!hasNumbers) {
    return { valid: false, error: 'Password must contain at least one number' };
  }
  if (!hasSpecialChar) {
    return { valid: false, error: 'Password must contain at least one special character' };
  }

  return { valid: true };
};

// Email validation function
const validateEmail = (email) => {
  return EMAIL_REGEX.test(email);
};

// Rate limiting middleware for user creation
export const createUserRateLimiter = rateLimit({
  windowMs: 15 * 60 * 1000,
  max: 5,
  message: 'Too many user creation attempts, please try again later',
  standardHeaders: true,
  legacyHeaders: false
});

// Migration: Create users table
const createUsersTable = () => {
  return new Promise((resolve, reject) => {
    db.run(`
      CREATE TABLE IF NOT EXISTS users (
        id TEXT PRIMARY KEY,
        email TEXT NOT NULL UNIQUE,
        password_hash TEXT NOT NULL,
        first_name TEXT,
        last_name TEXT,
        avatar_url TEXT,
        is_active BOOLEAN DEFAULT 1,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        last_login_at TIMESTAMP,
        metadata JSON DEFAULT '{}',
        CONSTRAINT email_format CHECK (email LIKE '%@%.%')
      )
    `, (err) => {
      if (err) reject(err);
      else resolve();
    });
  });
};

// Create index on email for uniqueness and fast lookups
const createEmailIndex = () => {
  return new Promise((resolve, reject) => {
    db.run(`
      CREATE UNIQUE INDEX IF NOT EXISTS idx_users_email ON users(email)
    `, (err) => {
      if (err) reject(err);
      else resolve();
    });
  });
};

// Create index on created_at for sorting
const createCreatedAtIndex = () => {
  return new Promise((resolve, reject) => {
    db.run(`
      CREATE INDEX IF NOT EXISTS idx_users_created_at ON users(created_at DESC)
    `, (err) => {
      if (err) reject(err);
      else resolve();
    });
  });
};

// Create index on is_active for filtering
const createActiveIndex = () => {
  return new Promise((resolve, reject) => {