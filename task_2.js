```javascript
// homepage.js - Homepage with integrated login button component

const ALLOWED_REDIRECTS = ['/', '/login', '/signup'];

const validateRedirect = (path) => {
  if (ALLOWED_REDIRECTS.includes(path)) {
    return path;
  }
  return '/';
};

const HomePage = () => {
  const handleLoginClick = () => {
    window.location.href = validateRedirect('/login');
  };

  const handleLogout = async () => {
    const csrfToken = getCsrfToken();
    try {
      await fetch('/api/logout', {
        method: 'POST',
        headers: {
          'X-CSRF-Token': csrfToken,
          'Content-Type': 'application/json'
        },
        credentials: 'include'
      });
      window.location.href = validateRedirect('/');
    } catch (e) {
      console.error('Logout failed:', e);
      window.location.href = validateRedirect('/');
    }
  };

  const getCsrfToken = () => {
    const name = 'csrftoken=';
    const decodedCookie = decodeURIComponent(document.cookie);
    const cookieArray = decodedCookie.split(';');
    for (let cookie of cookieArray) {
      cookie = cookie.trim();
      if (cookie.indexOf(name) === 0) {
        return cookie.substring(name.length);
      }
    }
    return '';
  };

  const isLoggedIn = () => {
    return document.body.getAttribute('data-authenticated') === 'true';
  };

  const currentUser = () => {
    const userEmail = document.body.getAttribute('data-user-email');
    return userEmail || null;
  };

  const renderHeader = () => {
    const header = document.createElement('header');
    header.className = 'navbar';
    header.setAttribute('role', 'navigation');
    header.setAttribute('aria-label', 'Main navigation');

    const nav = document.createElement('nav');
    nav.className = 'navbar-container';

    const logo = document.createElement('div');
    logo.className = 'navbar-logo';
    logo.textContent = 'DevFlow';
    logo.style.cursor = 'pointer';
    logo.onclick = () => window.location.href = validateRedirect('/');

    const navItems = document.createElement('div');
    navItems.className = 'navbar-items';

    const links = document.createElement('div');
    links.className = 'navbar-links';

    const featuresLink = document.createElement('a');
    featuresLink.href = '#features';
    featuresLink.textContent = 'Features';
    featuresLink.className = 'nav-link';

    const docsLink = document.createElement('a');
    docsLink.href = '#docs';
    docsLink.textContent = 'Documentation';
    docsLink.className = 'nav-link';

    links.appendChild(featuresLink);
    links.appendChild(docsLink);

    const authContainer = document.createElement('div');
    authContainer.className = 'auth-container';

    if (isLoggedIn()) {
      const userSpan = document.createElement('span');
      userSpan.className = 'user-email';
      userSpan.textContent = currentUser();

      const logoutBtn = document.createElement('button');
      logoutBtn.className = 'btn btn-logout';
      logoutBtn.textContent = 'Logout';
      logoutBtn.setAttribute('aria-label', 'Logout');
      logoutBtn.onclick = handleLogout;

      authContainer.appendChild(userSpan);
      authContainer.appendChild(logoutBtn);
    } else {
      const loginBtn = document.createElement('button');
      loginBtn.className = 'btn btn-primary btn-login';
      loginBtn.textContent = 'Login';
      loginBtn.setAttribute('aria-label', 'Login to your account');
      loginBtn.onclick = handleLoginClick;

      const signupBtn = document.createElement('button');
      signupBtn.className = '