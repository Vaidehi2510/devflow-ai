```python
"""
Login Button Component using Claude AI for styling and accessibility recommendations.
"""

import os
import anthropic


def get_model_name() -> str:
    """Get the model name from environment variable or use default."""
    return os.getenv("CLAUDE_MODEL", "claude-3-5-sonnet-20241022")


def generate_login_button_component() -> str:
    """
    Generate a reusable login button component using Claude AI
    to provide styling, hover states, and accessibility attributes.
    """
    try:
        client = anthropic.Anthropic()
        
        prompt = """Create a reusable login button component with the following requirements:

1. Design a login button component that includes:
   - Proper HTML/CSS styling
   - Hover states for better UX
   - Focus states for keyboard navigation
   - Accessibility attributes (aria-labels, role, etc.)
   - Active/disabled states
   
2. Provide a complete implementation that includes:
   - HTML structure
   - CSS styling with transitions
   - JavaScript for interactivity
   - Accessibility best practices
   
3. Include variations for:
   - Default state
   - Loading state
   - Disabled state
   - Error state
   
Return the complete component code as HTML/CSS/JavaScript that can be used standalone."""
        
        message = client.messages.create(
            model=get_model_name(),
            max_tokens=2048,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        
        if not message.content or len(message.content) == 0:
            raise ValueError("Empty response from Claude API")
        
        content = message.content[0]
        if not hasattr(content, 'text'):
            raise ValueError("Invalid response format from Claude API")
        
        return content.text
    except anthropic.APIError as e:
        raise RuntimeError(f"Claude API error: {str(e)}")
    except Exception as e:
        raise RuntimeError(f"Error generating login button component: {str(e)}")


def generate_react_component() -> str:
    """
    Generate a React-based login button component using Claude AI.
    """
    try:
        client = anthropic.Anthropic()
        
        prompt = """Create a reusable React login button component with:

1. Component features:
   - TypeScript types
   - Props for customization (text, onClick, disabled, loading, etc.)
   - Multiple variants (primary, secondary, danger)
   - Sizes (small, medium, large)
   
2. Styling approach:
   - CSS Modules or styled-components
   - Responsive design
   - Dark mode support
   - Smooth transitions
   
3. Accessibility features:
   - ARIA attributes
   - Keyboard navigation support
   - Screen reader friendly
   - Focus management
   
4. Include:
   - Component definition
   - Props interface
   - Usage examples
   - CSS styling
   
Return production-ready React component code."""
        
        message = client.messages.create(
            model=get_model_name(),
            max_tokens=2048,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        
        if not message.content or len(message.content) == 0:
            raise ValueError("Empty response from Claude API")
        
        content = message.content[0]
        if not hasattr(content, 'text'):
            raise ValueError("Invalid response format from Claude API")
        
        return content.text
    except anthropic.APIError as e:
        raise RuntimeError(f"Claude API error: {str(e)}")
    except Exception as e:
        raise RuntimeError(f"Error generating React component: {str(e)}")


def generate_accessible_button_guide() -> str:
    """
    Generate accessibility best practices guide for button components.
    """
    try:
        client = anthropic.Anthropic()
        
        prompt = """Provide a comprehensive guide on creating accessible button components with focus on:

1. WCAG 2.1 compliance requirements:
   - Color contrast ratios
   - Minimum size requirements
   - Focus indicators
   - Touch target sizes
   
2. Accessibility attributes:
   - aria-