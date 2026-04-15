import express from 'express';
import bcrypt from 'bcrypt';
import jwt from 'jsonwebtoken';
import { body, validationResult } from 'express-validator';
import dotenv from 'dotenv';
import { randomUUID } from 'crypto';
import rateLimit from 'express-rate-limit';
import csurf from 'csurf';

dotenv.config();

const app = express();

// Enforce HTTPS in production
app.use((req, res, next) => {
  if (process.env.NODE_ENV === 'production' && req.header('x-forwarded-proto') !== 'https') {
    return res.redirect(301, `https://${req.header('host')}${req.url}`);
  }
  next();
});

app.use(express.json());

const JWT_SECRET = process.env.JWT_SECRET;
if (!JWT_SECRET) throw new Error('JWT_SECRET not configured');
const BCRYPT_ROUNDS = 10;

// Mock database - replace with real database in production
const users = new Map();

// Validation middleware
const validateEmail = body('email').isEmail().normalizeEmail();
const validatePassword = body('password').isLength({ min: 8 }).withMessage('Password must be at least 8 characters');
const validateUsername = body('username').isLength({ min: 3 }).withMessage('Username must be at least 3 characters').matches(/^[a-zA-Z0-9_]+$/).withMessage('Username can only contain alphanumeric characters and underscores');

// Error handling middleware
const handleValidationErrors = (req, res, next) => {
  const errors = validationResult(req);
  if (!errors.isEmpty()) {
    return res.status(400).json({ errors: errors.array() });
  }
  next();
};

// Rate limiting middleware
const authLimiter = rateLimit({
  windowMs: 15 * 60 * 1000,
  max: 5,
  message: 'Too many authentication attempts, please try again later',
  standardHeaders: true,
  legacyHeaders: false,
});

// CSRF protection middleware
const csrfProtection = csurf({ cookie: false });

// Register endpoint
app.post('/api/auth/register', authLimiter, csrfProtection, [validateUsername, validateEmail, validatePassword], handleValidationErrors, async (req, res) => {
  try {
    const { username, email, password } = req.body;

    // Check if user already exists
    if (users.has(email)) {
      return res.status(409).json({ error: 'Email already registered' });
    }

    // Check if username is taken
    for (const user of users.values()) {
      if (user.username === username) {
        return res.status(409).json({ error: 'Username already taken' });
      }
    }

    // Hash password
    const hashedPassword = await bcrypt.hash(password, BCRYPT_ROUNDS);

    // Store user
    const newUser = {
      id: randomUUID(),
      username,
      email,
      password: hashedPassword,
      createdAt: new Date().toISOString()
    };

    users.set(email, newUser);

    // Generate JWT token
    const token = jwt.sign(
      { id: newUser.id, email: newUser.email, username: newUser.username },
      JWT_SECRET,
      { expiresIn: '7d' }
    );

    res.status(201).json({
      message: 'User registered successfully',
      token,
      user: {
        id: newUser.id,
        username: newUser.username,
        email: newUser.email
      }
    });
  } catch (error) {
    console.error('Registration error:', error);
    res.status(500).json({ error: 'Internal server error' });
  }
});

// Login endpoint
app.post('/api/auth/login', authLimiter, csrfProtection, [validateEmail, body('password').notEmpty().withMessage('Password is required')], handleValidationErrors, async (req, res) => {