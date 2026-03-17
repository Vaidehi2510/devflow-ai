```python
import unittest
from unittest.mock import patch, MagicMock, call
import sys
from io import StringIO
from anthropic import Anthropic

# Import the function to test
from task_2 import create_homepage_with_login


class TestCreateHomepageWithLogin(unittest.TestCase):
    """Test cases for the create_homepage_with_login function."""
    
    @patch('task_2.client')
    def test_function_exists(self, mock_client):
        """Test that the function can be called without errors."""
        mock_response = MagicMock()
        mock_response.content = [MagicMock(text="Test response")]
        mock_client.messages.create.return_value = mock_response
        
        # Should not raise an exception
        try:
            create_homepage_with_login()
        except Exception as e:
            self.fail(f"Function raised {type(e).__name__} unexpectedly!")
    
    @patch('task_2.client')
    def test_client_create_messages_called(self, mock_client):
        """Test that client.messages.create is called."""
        mock_response = MagicMock()
        mock_response.content = [MagicMock(text="Test response")]
        mock_client.messages.create.return_value = mock_response
        
        create_homepage_with_login()
        
        # Should be called 3 times (one for each turn)
        self.assertEqual(mock_client.messages.create.call_count, 3)
    
    @patch('task_2.client')
    def test_correct_model_used(self, mock_client):
        """Test that the correct Claude model is specified."""
        mock_response = MagicMock()
        mock_response.content = [MagicMock(text="Test response")]
        mock_client.messages.create.return_value = mock_response
        
        create_homepage_with_login()
        
        # Check all calls used the correct model
        for call_args in mock_client.messages.create.call_args_list:
            self.assertEqual(call_args[1]['model'], "claude-3-5-sonnet-20241022")
    
    @patch('task_2.client')
    def test_max_tokens_specified(self, mock_client):
        """Test that max_tokens parameter is set."""
        mock_response = MagicMock()
        mock_response.content = [MagicMock(text="Test response")]
        mock_client.messages.create.return_value = mock_response
        
        create_homepage_with_login()
        
        # Check that max_tokens is specified in calls
        calls = mock_client.messages.create.call_args_list
        self.assertIn('max_tokens', calls[0][1])
        self.assertIn('max_tokens', calls[1][1])
        self.assertIn('max_tokens', calls[2][1])
    
    @patch('task_2.client')
    def test_system_prompt_provided(self, mock_client):
        """Test that system prompt is provided to API."""
        mock_response = MagicMock()
        mock_response.content = [MagicMock(text="Test response")]
        mock_client.messages.create.return_value = mock_response
        
        create_homepage_with_login()
        
        # Check that system prompt is in all calls
        for call_args in mock_client.messages.create.call_args_list:
            self.assertIn('system', call_args[1])
            self.assertIsNotNone(call_args[1]['system'])
    
    @patch('task_2.client')
    def test_messages_history_maintained(self, mock_client):
        """Test that conversation history is maintained across calls."""
        mock_response = MagicMock()
        mock_response.content = [MagicMock(text="Test response")]
        mock_client.messages.create.return_value = mock_response
        
        create_homepage_with_login()
        
        # Get the messages from each call
        call1_messages = mock_client.messages.create