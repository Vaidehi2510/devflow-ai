```javascript
import { useState, useContext, createContext } from 'react';
import { useNavigate } from 'react-router-dom';

const AuthContext = createContext();

export const AuthProvider = ({ children }) => {
  const [user, setUser] = useState(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState(null);
  const [isAuthenticated, setIsAuthenticated] = useState(false);
  const [csrfToken, setCsrfToken] = useState(null);

  // Fetch CSRF token on mount
  useState(() => {
    const fetchCsrfToken = async () => {
      try {
        const response = await fetch('/api/auth/csrf-token', {
          method: 'GET',
          credentials: 'include',
        });
        if (response.ok) {
          const data = await response.json();
          setCsrfToken(data.csrfToken);
        }
      } catch (err) {
        console.error('Failed to fetch CSRF token');
      }
    };
    fetchCsrfToken();
  }, []);

  const validateCredentials = (email, password) => {
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    if (!emailRegex.test(email)) {
      return { valid: false, error: 'Login failed' };
    }
    if (password.length < 8) {
      return { valid: false, error: 'Login failed' };
    }
    return { valid: true };
  };

  const login = async (credentials) => {
    const validation = validateCredentials(credentials.email, credentials.password);
    if (!validation.valid) {
      return { success: false, error: validation.error };
    }

    setIsLoading(true);
    setError(null);
    try {
      if (!csrfToken) {
        throw new Error('Security validation failed');
      }

      const response = await fetch('/api/auth/login', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'X-CSRF-Token': csrfToken,
        },
        credentials: 'include',
        body: JSON.stringify(credentials),
      });

      if (!response.ok) {
        throw new Error('Login failed');
      }

      const data = await response.json();
      setUser(data.user);
      setIsAuthenticated(true);
      return { success: true, user: data.user };
    } catch (err) {
      const genericError = 'Login failed';
      setError(genericError);
      return { success: false, error: genericError };
    } finally {
      setIsLoading(false);
    }
  };

  const logout = async () => {
    try {
      await fetch('/api/auth/logout', {
        method: 'POST',
        credentials: 'include',
      });
    } catch (err) {
      console.error('Logout error');
    }
    setUser(null);
    setIsAuthenticated(false);
  };

  const value = {
    user,
    isLoading,
    error,
    isAuthenticated,
    login,
    logout,
  };

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
};

export const useAuth = () => {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error('useAuth must be used within AuthProvider');
  }
  return context;
};

export const LoginButton = ({ onSuccess }) => {
  const navigate = useNavigate();
  const { isLoading } = useAuth();
  const [showModal, setShowModal] = useState(false);
  const [credentials, setCredentials] = useState({ email: '', password: '' });
  const [modalError, setModalError] = useState(null);
  const { login } = useAuth();

  const handleLoginClick = () => {
    setShowModal(true);
    setModalError(null);
  };

  const validate