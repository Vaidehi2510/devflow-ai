class LoginButton extends HTMLElement {
  constructor() {
    super();
    this.attachShadow({ mode: 'open' });
    this.isLoading = false;
  }

  connectedCallback() {
    this.render();
    this.setupEventListeners();
  }

  setupEventListeners() {
    const button = this.shadowRoot.querySelector('button');
    if (!button) return;
    button.addEventListener('click', () => this.handleClick());
    button.addEventListener('keydown', (e) => this.handleKeydown(e));
  }

  async handleClick() {
    if (this.isLoading) return;
    
    this.isLoading = true;
    this.updateButtonState();
    
    try {
      const event = new CustomEvent('login-attempt', {
        detail: { timestamp: Date.now() },
        bubbles: true,
        composed: true
      });
      this.dispatchEvent(event);
      
      await new Promise(resolve => setTimeout(resolve, 1000));
    } catch (error) {
      console.error('Login error:', error);
    } finally {
      this.isLoading = false;
      this.updateButtonState();
    }
  }

  handleKeydown(e) {
    if (e.key === 'Enter' || e.key === ' ') {
      e.preventDefault();
      this.handleClick();
    }
  }

  updateButtonState() {
    const button = this.shadowRoot.querySelector('button');
    const spinner = this.shadowRoot.querySelector('.spinner');
    const text = this.shadowRoot.querySelector('.button-text');
    
    if (!button || !spinner || !text) return;
    
    button.disabled = this.isLoading;
    button.setAttribute('aria-busy', this.isLoading);
    spinner.style.display = this.isLoading ? 'inline-block' : 'none';
    text.style.opacity = this.isLoading ? '0.7' : '1';
  }

  render() {
    const template = document.createElement('template');
    template.innerHTML = `
      <style>
        :host {
          --primary-color: #007bff;
          --primary-hover: #0056b3;
          --primary-active: #003d82;
          --disabled-color: #6c757d;
          --border-radius: 6px;
          --transition-duration: 200ms;
        }

        button {
          display: inline-flex;
          align-items: center;
          justify-content: center;
          gap: 8px;
          padding: 10px 24px;
          font-size: 16px;
          font-weight: 600;
          color: white;
          background-color: var(--primary-color);
          border: none;
          border-radius: var(--border-radius);
          cursor: pointer;
          transition: all var(--transition-duration) ease-in-out;
          min-height: 44px;
          min-width: 44px;
          position: relative;
        }

        button:hover:not(:disabled) {
          background-color: var(--primary-hover);
          box-shadow: 0 2px 8px rgba(0, 123, 255, 0.3);
          transform: translateY(-2px);
        }

        button:active:not(:disabled) {
          background-color: var(--primary-active);
          transform: translateY(0);
          box-shadow: 0 1px 4px rgba(0, 123, 255, 0.2);
        }

        button:disabled {
          background-color: var(--disabled-color);
          cursor: not-allowed;
          opacity: 0.65;
        }

        button:focus-visible {
          outline: 3px solid var(--primary-color);
          outline-offset: 2px;
        }

        .spinner {
          display: none;
          width: 16px;
          height: 16px;
          border: 2px solid rgba(255, 255, 255, 0.3);
          border-top