```python
from anthropic import Anthropic

client = Anthropic()
conversation_history = []

def chat(user_message: str) -> str:
    """Send a message and get a response from Claude."""
    conversation_history.append({
        "role": "user",
        "content": user_message
    })
    
    response = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=8096,
        system="""You are a helpful coding assistant that helps build UI components and web applications.
When asked to create components, provide clean, well-structured code with proper validation and error handling.
Always explain your code and ask clarifying questions when needed.""",
        messages=conversation_history
    )
    
    assistant_message = response.content[0].text
    conversation_history.append({
        "role": "assistant",
        "content": assistant_message
    })
    
    return assistant_message

def main():
    """Main function to run the login page component builder."""
    print("=== Login Page Component Builder ===")
    print("This tool will help you build a login page component.")
    print("Type 'exit' to quit.\n")
    
    # Initial request for the login component
    initial_prompt = """I need to create a login page component with:
1. Email and password input fields
2. A submit button
3. Form validation logic (email format, password requirements)
4. Error messages for invalid inputs
5. Success handling

Please provide a complete, clean Python implementation that can be used as a reusable component."""
    
    print(f"User: {initial_prompt}\n")
    response = chat(initial_prompt)
    print(f"Assistant: {response}\n")
    
    # Interactive conversation loop
    while True:
        user_input = input("You: ").strip()
        if user_input.lower() == 'exit':
            print("Thank you for using the Login Page Component Builder!")
            break
        if not user_input:
            continue
            
        response = chat(user_input)
        print(f"\nAssistant: {response}\n")

if __name__ == "__main__":
    main()
```