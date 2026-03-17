```python
import anthropic


def create_login_button_component():
    """Create a login button component using Claude API."""
    client = anthropic.Anthropic()
    
    message = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=1024,
        messages=[
            {
                "role": "user",
                "content": """Create a reusable login button component in React/JSX format. 
                The component should:
                1. Have styling with hover effects
                2. Include a click handler for login
                3. Show loading state
                4. Be reusable with props for customization
                5. Include proper TypeScript types if applicable
                
                Provide just the component code without explanations."""
            }
        ]
    )
    
    component_code = message.content[0].text
    
    print("=" * 60)
    print("LOGIN BUTTON COMPONENT")
    print("=" * 60)
    print(component_code)
    print("=" * 60)
    
    return component_code


def main():
    """Main function to demonstrate the login button component generation."""
    print("\nGenerating Login Button Component...\n")
    create_login_button_component()
    print("\nComponent generation complete!")


if __name__ == "__main__":
    main()
```