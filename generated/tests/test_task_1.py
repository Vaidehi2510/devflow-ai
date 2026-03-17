```python
import unittest
from unittest.mock import Mock, patch, MagicMock
import anthropic
from task_1 import (
    create_login_button_component,
    create_button_styles,
    create_component_examples,
    create_comprehensive_component,
    main,
)


class TestCreateLoginButtonComponent(unittest.TestCase):
    """Test suite for create_login_button_component function."""

    @patch("task_1.anthropic.Anthropic")
    def test_create_login_button_component_returns_string(self, mock_anthropic):
        """Test that create_login_button_component returns a string."""
        mock_client = MagicMock()
        mock_anthropic.return_value = mock_client

        mock_message = MagicMock()
        mock_message.content = [MagicMock(text="<button>Login</button>")]
        mock_client.messages.create.return_value = mock_message

        result = create_login_button_component()

        self.assertIsInstance(result, str)
        self.assertEqual(result, "<button>Login</button>")

    @patch("task_1.anthropic.Anthropic")
    def test_create_login_button_component_calls_api(self, mock_anthropic):
        """Test that create_login_button_component calls the Claude API."""
        mock_client = MagicMock()
        mock_anthropic.return_value = mock_client

        mock_message = MagicMock()
        mock_message.content = [MagicMock(text="component code")]
        mock_client.messages.create.return_value = mock_message

        create_login_button_component()

        mock_client.messages.create.assert_called_once()
        call_args = mock_client.messages.create.call_args
        self.assertEqual(call_args.kwargs["model"], "claude-3-5-sonnet-20241022")
        self.assertEqual(call_args.kwargs["max_tokens"], 1024)

    @patch("task_1.anthropic.Anthropic")
    def test_create_login_button_component_message_structure(self, mock_anthropic):
        """Test that the API is called with correct message structure."""
        mock_client = MagicMock()
        mock_anthropic.return_value = mock_client

        mock_message = MagicMock()
        mock_message.content = [MagicMock(text="component")]
        mock_client.messages.create.return_value = mock_message

        create_login_button_component()

        call_args = mock_client.messages.create.call_args
        messages = call_args.kwargs["messages"]
        self.assertEqual(len(messages), 1)
        self.assertEqual(messages[0]["role"], "user")
        self.assertIn("login button", messages[0]["content"].lower())

    @patch("builtins.print")
    @patch("task_1.anthropic.Anthropic")
    def test_create_login_button_component_prints_output(
        self, mock_anthropic, mock_print
    ):
        """Test that the function prints the generated component."""
        mock_client = MagicMock()
        mock_anthropic.return_value = mock_client

        mock_message = MagicMock()
        mock_message.content = [MagicMock(text="test component")]
        mock_client.messages.create.return_value = mock_message

        create_login_button_component()

        print_calls = [str(call) for call in mock_print.call_args_list]
        self.assertTrue(any("Generated Login Button Component" in str(call) for call in print_calls))


class TestCreateButtonStyles(unittest.TestCase):
    """Test suite for create_button_styles function."""

    @patch("task_1.anthropic.Anthropic")
    def test_create_button_styles_returns_string(self, mock_anthropic):
        """Test that create_button_styles returns a string."""
        mock_client = MagicMock()
        mock_anthropic.return_value = mock_client

        mock_