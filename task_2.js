const jwt = require('jsonwebtoken');
const crypto = require('crypto');

const JWT_SECRET = process.env.JWT_SECRET;
const JWT_REFRESH_SECRET = process.env.JWT_REFRESH_SECRET;
const ACCESS_TOKEN_EXPIRY = '15m';
const REFRESH_TOKEN_EXPIRY = '7d';

if (!JWT_SECRET) {
  throw new Error('JWT_SECRET environment variable is required');
}
if (!JWT_REFRESH_SECRET) {
  throw new Error('JWT_REFRESH_SECRET environment variable is required');
}

class TokenManager {
  constructor(blacklistStore = null) {
    this.blacklistStore = blacklistStore;
  }

  generateAccessToken(payload) {
    return jwt.sign(payload, JWT_SECRET, { expiresIn: ACCESS_TOKEN_EXPIRY });
  }

  generateRefreshToken(payload) {
    return jwt.sign(payload, JWT_REFRESH_SECRET, { expiresIn: REFRESH_TOKEN_EXPIRY });
  }

  generateTokenPair(userId, email) {
    const payload = { userId, email };
    return {
      accessToken: this.generateAccessToken(payload),
      refreshToken: this.generateRefreshToken(payload),
    };
  }

  verifyAccessToken(token) {
    try {
      return jwt.verify(token, JWT_SECRET);
    } catch (error) {
      throw new Error('Invalid credentials');
    }
  }

  async verifyRefreshToken(token) {
    try {
      if (this.blacklistStore) {
        const isRevoked = await this.blacklistStore.isTokenRevoked(token);
        if (isRevoked) {
          throw new Error('Invalid credentials');
        }
      }
      return jwt.verify(token, JWT_REFRESH_SECRET);
    } catch (error) {
      if (error.message === 'Invalid credentials') {
        throw error;
      }
      throw new Error('Invalid credentials');
    }
  }

  async revokeRefreshToken(token) {
    if (this.blacklistStore) {
      const decoded = jwt.decode(token);
      const ttl = decoded && decoded.exp ? decoded.exp - Math.floor(Date.now() / 1000) : 0;
      await this.blacklistStore.addTokenToBlacklist(token, Math.max(ttl, 0));
    }
  }
}

const tokenManager = new TokenManager();

const authMiddleware = (req, res, next) => {
  try {
    const authHeader = req.headers.authorization;

    if (!authHeader || !authHeader.startsWith('Bearer ')) {
      return res.status(401).json({ error: 'Invalid credentials' });
    }

    const token = authHeader.slice(7);
    const decoded = tokenManager.verifyAccessToken(token);
    req.user = decoded;
    next();
  } catch (error) {
    return res.status(401).json({ error: 'Invalid credentials' });
  }
};

const validateJWTFormat = (token) => {
  const jwtRegex = /^[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+$/;
  return typeof token === 'string' && jwtRegex.test(token);
};

const rateLimitStore = new Map();

const checkRateLimit = (identifier, limit = 5, windowMs = 60000) => {
  const now = Date.now();
  if (!rateLimitStore.has(identifier)) {
    rateLimitStore.set(identifier, []);
  }
  
  const timestamps = rateLimitStore.get(identifier).filter(ts => now - ts < windowMs);
  rateLimitStore.set(identifier, timestamps);
  
  if (timestamps.length >= limit) {
    return false;
  }
  
  timestamps.push(now);
  rateLimitStore.set(identifier, timestamps);
  return true;
};

const refreshTokenHandler = async (req, res) => {
  try {
    const { refreshToken } = req.body;