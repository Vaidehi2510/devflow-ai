```python
import anthropic
import json


def create_login_button_component():
    """Generate a login button component using Claude API."""
    client = anthropic.Anthropic()

    message = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=1024,
        messages=[
            {
                "role": "user",
                "content": """Create a reusable login button component in React/JSX that:
1. Has proper styling with a design system approach
2. Includes hover states
3. Shows loading state
4. Is accessible (ARIA labels, keyboard navigation)
5. Includes TypeScript types
6. Has proper documentation

Return ONLY the complete component code as a single string, no markdown formatting.""",
            }
        ],
    )

    component_code = message.content[0].text

    print("Generated Login Button Component:")
    print("=" * 60)
    print(component_code)
    print("=" * 60)

    return component_code


def create_button_styles():
    """Generate CSS/Tailwind styles for the button component."""
    client = anthropic.Anthropic()

    message = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=1024,
        messages=[
            {
                "role": "user",
                "content": """Create comprehensive Tailwind CSS classes for a professional login button with:
1. Base styles (background, text, padding)
2. Hover states
3. Active/pressed states
4. Disabled state
5. Loading state with animation
6. Focus states for accessibility
7. Responsive design

Return ONLY the CSS/Tailwind code as a single string.""",
            }
        ],
    )

    styles = message.content[0].text

    print("\nGenerated Button Styles:")
    print("=" * 60)
    print(styles)
    print("=" * 60)

    return styles


def create_component_examples():
    """Generate usage examples for the login button component."""
    client = anthropic.Anthropic()

    message = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=1024,
        messages=[
            {
                "role": "user",
                "content": """Create 5 different usage examples for a LoginButton component showing:
1. Basic usage
2. With loading state
3. Disabled state
4. With custom click handler
5. With different sizes/variants

Return ONLY the code examples as a single string, no markdown.""",
            }
        ],
    )

    examples = message.content[0].text

    print("\nComponent Usage Examples:")
    print("=" * 60)
    print(examples)
    print("=" * 60)

    return examples


def create_comprehensive_component():
    """Create a complete, production-ready login button component."""
    client = anthropic.Anthropic()

    prompt = """Create a complete, production-ready LoginButton component in React/TypeScript with:

1. Component Structure:
   - Accept props for text, onClick handler, loading state, disabled state
   - Support size variants (sm, md, lg)
   - Support color variants (primary, secondary, danger)
   
2. Features:
   - Smooth hover and active transitions
   - Loading spinner animation
   - Disabled state styling
   - Full accessibility (ARIA labels, keyboard support)
   - TypeScript interfaces for props
   
3. Styling:
   - Use Tailwind CSS classes
   - Modern, professional appearance
   - Consistent with design system
   - Dark mode support
   
4. Include:
   - Proper documentation/JSDoc comments
   - PropTypes or TypeScript types
   - Export statement
   - A simple loading spinner component

Return the complete, ready-to-use component code."""

    message = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=2000,
        messages=[{"role": "user", "content": prompt}],
    )

    component = message.content[0].text
    return component


def main():
    """Main function to generate and display all login button components."""
    print("\n