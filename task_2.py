```python
"""
Homepage with integrated login button component.
Uses Claude AI to generate responsive HTML/CSS for the homepage layout.
"""

import anthropic
import os
import re
from html import escape


def validate_api_key():
    """Validate that ANTHROPIC_API_KEY environment variable is set."""
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        raise ValueError("ANTHROPIC_API_KEY environment variable is not set")
    return api_key


def sanitize_html_content(html_content):
    """Sanitize HTML content to prevent XSS and malicious JavaScript."""
    if not isinstance(html_content, str):
        raise ValueError("HTML content must be a string")
    
    if len(html_content) == 0:
        raise ValueError("HTML content cannot be empty")
    
    dangerous_patterns = [
        r'on\w+\s*=',
        r'<script[^>]*>.*?</script>',
        r'javascript:',
        r'data:text/html',
    ]
    
    for pattern in dangerous_patterns:
        if re.search(pattern, html_content, re.IGNORECASE | re.DOTALL):
            raise ValueError(f"Potentially malicious content detected: {pattern}")
    
    return html_content


def validate_file_path(filename):
    """Validate file path to prevent path traversal attacks."""
    if not isinstance(filename, str):
        raise ValueError("Filename must be a string")
    
    if "/" in filename or "\\" in filename or ".." in filename:
        raise ValueError("Invalid filename: path traversal detected")
    
    if not filename.endswith(".html"):
        raise ValueError("Filename must have .html extension")
    
    return filename


def generate_homepage_with_login():
    """Generate a responsive homepage with an integrated login button using Claude."""
    
    try:
        validate_api_key()
    except ValueError as e:
        print(f"✗ API key validation failed: {e}")
        raise
    
    try:
        client = anthropic.Anthropic()
    except Exception as e:
        print(f"✗ Failed to create Anthropic client: {e}")
        raise
    
    prompt = """Generate a complete, production-ready HTML page for a modern homepage with an integrated login button component. 

Requirements:
1. The login button should be prominently positioned in the top-right corner of the navigation bar
2. Include responsive CSS that adapts to mobile (320px), tablet (768px), and desktop (1200px+) screen sizes
3. The page should have:
   - A modern navigation bar with logo/brand name
   - A hero section with a compelling headline and call-to-action
   - Featured content sections
   - A footer
4. The login button should:
   - Have a distinctive, professional design
   - Include a hover effect
   - Be fully responsive and accessible
   - Open a modal dialog when clicked (with JavaScript)
5. Include a basic login modal form with email and password fields
6. Use modern CSS with flexbox/grid for layout
7. Include smooth transitions and animations
8. Ensure proper spacing and typography

Provide the complete HTML code with embedded CSS and JavaScript. Make it visually appealing and professional."""

    try:
        message = client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=4096,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )
    except Exception as e:
        print(f"✗ Failed to generate content from Claude: {e}")
        raise
    
    try:
        html_content = message.content[0].text
    except (IndexError, AttributeError) as e:
        print(f"✗ Failed to extract content from response: {e}")
        raise
    
    try:
        html_content = sanitize_html_content(html_content)
    except ValueError as e:
        print(f"✗ HTML content validation failed: {e}")
        raise
    
    try:
        filename = "homepage.html"
        filename = validate_file_path(filename)
        
        with