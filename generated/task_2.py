```python
import os
from anthropic import Anthropic

client = Anthropic()

def create_homepage_with_login():
    """Create a homepage layout with login button using Claude API."""
    conversation_history = []
    
    system_prompt = """You are a web development assistant helping create HTML/CSS templates for a homepage with a login button. 
    You should provide clean, modern, and responsive code.
    When asked to create or modify layouts, provide complete HTML and CSS code that can be saved to files."""
    
    initial_request = """Create a modern homepage HTML template with a login button integrated into the header/navigation area. 
    The homepage should include:
    1. A header with navigation
    2. A login button positioned in the top-right of the header
    3. A hero section with welcome content
    4. Responsive design that works on mobile and desktop
    
    Provide the complete HTML code with embedded CSS."""
    
    conversation_history.append({
        "role": "user",
        "content": initial_request
    })
    
    print("Creating homepage with login button...")
    print("-" * 60)
    
    response = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=2048,
        system=system_prompt,
        messages=conversation_history
    )
    
    assistant_message = response.content[0].text
    conversation_history.append({
        "role": "assistant",
        "content": assistant_message
    })
    
    print(assistant_message)
    print("-" * 60)
    
    refine_request = """Now, let's also create a separate CSS file to keep styles organized. 
    Please provide:
    1. A clean, separate CSS file with all the styles
    2. An updated HTML file that references the external CSS
    3. Make sure the login button has hover effects and is properly styled
    
    Use modern CSS with flexbox for layout."""
    
    conversation_history.append({
        "role": "user",
        "content": refine_request
    })
    
    print("\nRefining the design with separate CSS file...")
    print("-" * 60)
    
    response = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=2048,
        system=system_prompt,
        messages=conversation_history
    )
    
    assistant_message = response.content[0].text
    conversation_history.append({
        "role": "assistant",
        "content": assistant_message
    })
    
    print(assistant_message)
    print("-" * 60)
    
    implementation_request = """Perfect! Now let's prepare the actual files. 
    Please provide:
    1. The complete HTML code for index.html
    2. The complete CSS code for styles.css
    3. Any JavaScript code needed for the login button interaction
    
    Format each file separately with clear markers."""
    
    conversation_history.append({
        "role": "user",
        "content": implementation_request
    })
    
    print("\nGenerating implementation files...")
    print("-" * 60)
    
    response = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=3000,
        system=system_prompt,
        messages=conversation_history
    )
    
    final_response = response.content[0].text
    conversation_history.append({
        "role": "assistant",
        "content": final_response
    })
    
    print(final_response)
    print("-" * 60)
    
    html_content = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Modern Homepage with Login</title>
    <link rel="stylesheet" href="styles.css">
</head>
<body>
    <header class="header">
        <div class="header-container">
            <div class="logo">
                <h1>MyApp</h1>
            </div>
            <nav class="navigation