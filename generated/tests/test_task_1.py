aria-label, aria-describedby, aria-pressed
   - role attributes
   - disabled states
   - Loading states with aria-busy
   
3. Keyboard navigation:
   - Tab order management
   - Enter/Space key handling
   - Focus trap management
   
4. Screen reader support:
   - Semantic HTML
   - Descriptive labels
   - State announcements
   
5. Mobile and touch interactions:
   - Touch target sizing
   - Touch feedback states
   
Return a detailed guide with examples and best practices."""
        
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
        raise RuntimeError(f"Error generating accessibility guide: {str(e)}")
```

Let me write comprehensive unit tests for this file:

```python
import unittest
from unittest.mock import patch, MagicMock
import os
import anthropic
from task_1 import (
    get_model_name,
    generate_login_button_component,
    generate_react_component,
    generate_accessible_button_guide
)


class TestGetModelName(unittest.TestCase):
    """Tests for get_model_name function."""
    
    def test_get_model_name_default(self):
        """Test get_model_name returns default model when env var not set."""
        with patch.dict(os.environ, {}, clear=False):
            if "CLAUDE_MODEL" in os.environ:
                del os.environ["CLAUDE_MODEL"]
            result = get_model_name()
            self.assertEqual(result, "claude-3-5-sonnet-20241022")
    
    def test_get_model_name_from_env(self):
        """Test get_model_name returns value from environment variable."""
        test_model = "claude-custom-model"
        with patch.dict(os.environ, {"CLAUDE_MODEL": test_model}):
            result = get_model_name()
            self.assertEqual(result, test_model)


class TestGenerateLoginButtonComponent(unittest.TestCase):
    """Tests for generate_login_button_component function."""
    
    @patch('task_1.anthropic.Anthropic')
    def test_generate_login_button_component_success(self, mock_anthropic):
        """Test successful generation of login button component."""
        mock_client = MagicMock()
        mock_anthropic.return_value = mock_client
        
        mock_content = MagicMock()
        mock_content.text = "<button>Login</button>"
        
        mock_message = MagicMock()
        mock_message.content = [mock_content]
        
        mock_client.messages.create.return_value = mock_message
        
        result = generate_login_button_component()
        
        self.assertEqual(result, "<button>Login</button>")
        mock_client.messages.create.assert_called_once()
    
    @patch('task_1.anthropic.Anthropic')
    def test_generate_login_button_component_empty_response(self, mock_anthropic):
        """Test handling of empty response from API."""
        mock_client = MagicMock()
        mock_anthropic.return_value = mock_client
        
        mock_message = MagicMock()
        mock_message.content = []
        
        mock_client.messages.create.return_value = mock_message
        
        with self.assertRaises(RuntimeError) as context:
            generate_login_button_component()
        
        self.assertIn("Empty response", str(context.exception))
    
    @patch('task_1.anthrop