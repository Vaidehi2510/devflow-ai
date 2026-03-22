```python
import anthropic
import os
from pathlib import Path

def generate_homepage_with_login():
    """Generate HTML homepage layout with login button integrated."""
    
    client = anthropic.Anthropic()
    
    prompt = """Create a complete HTML homepage layout with a login button prominently positioned in the header/navigation bar.

Requirements:
1. Create a modern, responsive homepage
2. Include a header/navigation bar with logo
3. Position a login button prominently in the top-right corner
4. Add some sample content sections below the header
5. Use inline CSS for styling
6. Make it visually appealing with good spacing and colors
7. Include hover effects for the login button

Generate the complete HTML code that can be saved and opened directly in a browser."""

    try:
        model = os.getenv('CLAUDE_MODEL', 'claude-3-5-sonnet-20241022')
        
        message = client.messages.create(
            model=model,
            max_tokens=2048,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
    except anthropic.APIError as e:
        print(f"API error occurred: {e}")
        raise
    except anthropic.AuthenticationError as e:
        print(f"Authentication error: {e}")
        raise
    except anthropic.RateLimitError as e:
        print(f"Rate limit exceeded: {e}")
        raise
    
    if not message.content or len(message.content) == 0 or not hasattr(message.content[0], 'text'):
        print("Invalid API response structure")
        raise ValueError("API response does not contain expected text content")
    
    html_content = message.content[0].text
    
    output_dir = os.path.abspath('./output')
    os.makedirs(output_dir, exist_ok=True)
    
    filepath = os.path.join(output_dir, 'homepage.html')
    filepath = os.path.abspath(filepath)
    
    if not filepath.startswith(os.path.abspath(output_dir)):
        raise ValueError("Invalid file path - path traversal attempt detected")
    
    with open(filepath, "w") as f:
        f.write(html_content)
    
    os.chmod(filepath, 0o600)
    
    print("Homepage with login button has been generated!")
    print(f"File saved as: {filepath}")
    print("\nGenerated content preview:")
    print("=" * 50)
    print(html_content[:500] + "..." if len(html_content) > 500 else html_content)
    print("=" * 50)
    
    return html_content

if __name__ == "__main__":
    generate_homepage_with_login()
```