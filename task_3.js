```javascript
class AuthenticationManager {
  constructor() {
    this.isAuthenticated = false;
    this.user = null;
    this.loginButton = document.getElementById('login-button');
    this.errorContainer = document.getElementById('error-message');
    this.loadingSpinner = document.getElementById('loading-spinner');
    this.authModal = document.getElementById('auth-modal');
    this.loginForm = document.getElementById('login-form');
    this.closeModalButton = document.getElementById('close-modal');
    this.API_BASE_URL = process.env.REACT_APP_API_URL || 'https://localhost:5000';
    this.loginAttempts = 0;
    this.lastLoginAttemptTime = 0;
    this.maxLoginAttempts = 5;
    this.lockoutDuration = 15 * 60 * 1000;
    
    this.validateApiUrl();
    this.initializeListeners();
    this.checkAuthStatus();
  }

  validateApiUrl() {
    if (process.env.NODE_ENV === 'production' && !this.API_BASE_URL.startsWith('https')) {
      throw new Error('API must use HTTPS in production');
    }
  }

  initializeListeners() {
    if (this.loginButton) {
      this.loginButton.addEventListener('click', (e) => this.handleLoginClick(e));
    }

    if (this.closeModalButton) {
      this.closeModalButton.addEventListener('click', () => this.closeAuthModal());
    }

    if (this.loginForm) {
      this.loginForm.addEventListener('submit', (e) => this.handleLoginSubmit(e));
    }

    if (this.authModal) {
      window.addEventListener('click', (e) => {
        if (e.target === this.authModal) {
          this.closeAuthModal();
        }
      });
    }
  }

  handleLoginClick(event) {
    event.preventDefault();
    this.clearErrors();
    
    if (this.authModal) {
      this.openAuthModal();
    } else {
      this.navigateToLoginPage();
    }
  }

  openAuthModal() {
    if (this.authModal) {
      this.authModal.style.display = 'block';
      document.body.style.overflow = 'hidden';
      
      if (this.loginForm) {
        this.loginForm.reset();
        const emailInput = this.loginForm.querySelector('input[type="email"]');
        if (emailInput) {
          emailInput.focus();
        }
      }
    }
  }

  closeAuthModal() {
    if (this.authModal) {
      this.authModal.style.display = 'none';
      document.body.style.overflow = 'auto';
      this.clearErrors();
    }
  }

  navigateToLoginPage() {
    window.location.href = '/login';
  }

  async handleLoginSubmit(event) {
    event.preventDefault();
    
    const emailInput = this.loginForm.querySelector('input[name="email"]')?.value;
    const passwordInput = this.loginForm.querySelector('input[name="password"]')?.value;

    const email = emailInput?.trim();
    const password = passwordInput?.trim();

    if (!this.validateInputs(email, password)) {
      return;
    }

    if (!this.checkRateLimit()) {
      this.displayError(`Too many login attempts. Please try again in ${Math.ceil((this.lockoutDuration - (Date.now() - this.lastLoginAttemptTime)) / 1000 / 60)} minutes.`);
      return;
    }

    await this.authenticate(email, password);
  }

  validateInputs(email, password) {
    this.clearErrors();

    if (!email || !email.trim()) {
      this.displayError('Email is required');
      return false;
    }

    if (!this.isValidEmail(email)) {
      this.displayError('Please enter a valid email address');
      return false;
    }

    if (!password || !password