```javascript
class LoginButton {
  constructor(config = {}) {
    this.validateConfig(config);
    this.config = {
      text: config.text || 'Login',
      redirectUrl: config.redirectUrl || '/login',
      className: config.className || 'login-btn',
      position: config.position || 'header',
      ...config
    };
    this.button = null;
  }

  validateConfig(config) {
    if (config.text && typeof config.text !== 'string') {
      throw new Error('Invalid config: text must be a string');
    }
    if (config.className && typeof config.className !== 'string') {
      throw new Error('Invalid config: className must be a string');
    }
    if (config.redirectUrl && !this.isValidRedirectUrl(config.redirectUrl)) {
      throw new Error('Invalid config: redirectUrl must be a relative URL starting with /');
    }
  }

  isValidRedirectUrl(url) {
    if (typeof url !== 'string') {
      return false;
    }
    try {
      const urlObj = new URL(url, window.location.origin);
      const baseUrl = new URL(window.location.origin);
      return urlObj.origin === baseUrl.origin;
    } catch {
      return url.startsWith('/') && !url.includes('//');
    }
  }

  isValidSelector(selector) {
    if (typeof selector !== 'string') {
      return false;
    }
    if (selector.trim() === '') {
      return false;
    }
    try {
      document.querySelector(selector);
      return true;
    } catch {
      return false;
    }
  }

  createButton() {
    this.button = document.createElement('button');
    this.button.textContent = this.config.text;
    this.button.setAttribute('aria-label', 'Login button');
    const classNames = this.config.className.split(' ');
    classNames.forEach(className => {
      if (className.trim()) {
        this.button.classList.add(className.trim());
      }
    });
    this.button.addEventListener('click', () => this.handleClick());
    return this.button;
  }

  handleClick() {
    if (this.isValidRedirectUrl(this.config.redirectUrl)) {
      window.location.href = this.config.redirectUrl;
    }
  }

  render(targetSelector) {
    if (!this.isValidSelector(targetSelector)) {
      console.error(`Invalid target selector: ${targetSelector}`);
      return;
    }
    
    const target = document.querySelector(targetSelector);
    if (!target) {
      console.error(`Target element not found: ${targetSelector}`);
      return;
    }
    
    const button = this.createButton();
    target.appendChild(button);
  }

  remove() {
    if (this.button) {
      this.button.remove();
    }
  }
}

class Homepage {
  constructor() {
    this.loginButton = null;
    this.init();
  }

  init() {
    this.setupNavbar();
    this.setupResponsive();
  }

  setupNavbar() {
    const navbar = document.querySelector('nav') || this.createNavbar();
    
    this.loginButton = new LoginButton({
      text: 'Login',
      redirectUrl: '/login',
      className: 'btn btn-login'
    });

    const navRight = navbar.querySelector('.nav-right') || this.createNavRight(navbar);
    this.loginButton.render('.nav-right');
  }

  createNavbar() {
    const navbar = document.createElement('nav');
    navbar.className = 'navbar';
    navbar.innerHTML = `
      <div class="navbar-container">
        <div class="navbar-brand">
          <h1>DevFlow</h1>
        </div>
        <div class="nav-right"></div>
      </div>
    `;
    document.body.insertBefore(navbar, document.body.firstChild);
    return navbar;
  }

  createNavRight