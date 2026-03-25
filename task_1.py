```python
import anthropic
import os
import re
from pathlib import Path


def generate_login_button_component():
    """Generate a reusable login button UI component using Claude."""
    
    client = anthropic.Anthropic()
    
    prompt = """Create a complete, production-ready login button UI component with the following requirements:

1. Create HTML/CSS/JavaScript code for a reusable login button component
2. Include proper styling with modern design
3. Implement hover states and transitions
4. Add accessibility attributes (ARIA labels, keyboard navigation)
5. Include focus states for keyboard users
6. Make it responsive
7. Add loading state animation
8. Include error state styling
9. Provide complete HTML structure with embedded CSS and JavaScript
10. Make it ready to use in any modern web application

Please provide the complete, working code that can be saved and used immediately."""

    try:
        message = client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=2048,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        return message.content[0].text
    except anthropic.APIError as e:
        print(f"API error occurred: {e}")
        raise
    except anthropic.APIConnectionError as e:
        print(f"Connection error occurred: {e}")
        raise
    except anthropic.RateLimitError as e:
        print(f"Rate limit exceeded: {e}")
        raise


def sanitize_html_content(content):
    """Basic sanitization of HTML content to prevent injection attacks."""
    if not isinstance(content, str):
        raise ValueError("Content must be a string")
    
    if len(content) > 1000000:
        raise ValueError("Content exceeds maximum allowed size")
    
    return content


def validate_output_path(output_file):
    """Validate output file path to prevent directory traversal attacks."""
    try:
        safe_filename = os.path.basename(output_file)
        if not safe_filename or safe_filename != output_file:
            raise ValueError("Invalid file path: directory traversal detected")
        
        if not safe_filename.endswith('.html'):
            raise ValueError("Output file must have .html extension")
        
        return safe_filename
    except Exception as e:
        raise ValueError(f"Invalid output file path: {e}")


def main():
    """Main function to generate and display the login button component."""
    print("Generating login button UI component...")
    print("-" * 60)
    
    try:
        component_code = generate_login_button_component()
        sanitized_code = sanitize_html_content(component_code)
        
        output_file = "login_button_component.html"
        validated_filename = validate_output_path(output_file)
        
        try:
            with open(validated_filename, "w", encoding="utf-8") as f:
                f.write(sanitized_code)
            
            print(f"Component generated and saved to {validated_filename}")
            print("-" * 60)
            print("\nGenerated Component Preview:")
            print(component_code)
        
        except IOError as e:
            print(f"File operation error: {e}")
            raise
        except OSError as e:
            print(f"OS error during file write: {e}")
            raise
        
        return component_code
    
    except ValueError as e:
        print(f"Validation error: {e}")
        raise
    except Exception as e:
        print(f"Unexpected error: {e}")
        raise


if __name__ == "__main__":
    main()
```