```python
import anthropic
import json
import os
import re
from pathlib import Path

def validate_filename(filename):
    """Validate filename to prevent directory traversal attacks."""
    filename = os.path.basename(filename)
    if not filename or '..' in filename:
        raise ValueError("Invalid filename")
    if not re.match(r'^[a-zA-Z0-9._-]+$', filename):
        raise ValueError("Filename contains invalid characters")
    return filename

def validate_api_response(message):
    """Validate that API response has expected structure."""
    if not hasattr(message, 'content') or not message.content:
        raise ValueError("Invalid API response: missing content")
    if len(message.content) == 0:
        raise ValueError("Invalid API response: empty content")
    if not hasattr(message.content[0], 'text'):
        raise ValueError("Invalid API response: missing text attribute")
    return message.content[0].text

def sanitize_code(code, code_type='html'):
    """Basic validation of generated code before writing."""
    if not isinstance(code, str) or len(code.strip()) == 0:
        raise ValueError("Generated code is empty or invalid")
    
    if code_type == 'html':
        if not any(tag in code.lower() for tag in ['<!doctype', '<html', '<head', '<body']):
            raise ValueError("Generated content does not appear to be valid HTML")
    elif code_type == 'react':
        if not any(keyword in code for keyword in ['import', 'export', 'function', 'const', 'return']):
            raise ValueError("Generated content does not appear to be valid React code")
    
    return code

def generate_login_button_homepage():
    """
    Generate HTML code for a homepage with an integrated login button
    using Claude API to create clean, modern code.
    """
    client = anthropic.Anthropic()
    
    prompt = """Generate clean, modern HTML code for a homepage with an integrated login button. 
    The login button should be positioned in the header/navigation area. 
    Include:
    1. A header/navigation bar with the login button on the right side
    2. Basic styling with CSS (embedded or inline)
    3. A homepage main content area below the header
    4. Make it responsive and professional looking
    5. Include some sample content sections
    
    Return ONLY the complete HTML code, no explanations."""
    
    try:
        message = client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=2048,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        
        html_code = validate_api_response(message)
        html_code = sanitize_code(html_code, 'html')
        return html_code
    except anthropic.APIError as e:
        raise ValueError(f"Claude API error: {str(e)}")
    except Exception as e:
        raise ValueError(f"Error generating HTML: {str(e)}")


def generate_react_login_button():
    """
    Generate React component code for a homepage with login button
    using Claude API.
    """
    client = anthropic.Anthropic()
    
    prompt = """Generate clean React component code for a homepage with an integrated login button.
    The login button should be in the header/navigation area on the right side.
    Include:
    1. A Header component with navigation and login button
    2. A HomePage component that uses the Header
    3. Tailwind CSS classes for styling (no separate CSS file)
    4. Responsive design
    5. Mock functions for button click handling
    6. Professional and modern appearance
    
    Return ONLY the complete React JSX code, no explanations or markdown."""
    
    try:
        message = client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=2048,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        
        react_code = validate_api_response(message)
        react_code = sanitize_code(react_code, 'react')
        return react_code