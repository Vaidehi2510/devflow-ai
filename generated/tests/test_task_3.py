```python
import unittest
from unittest.mock import patch, MagicMock, Mock
import anthropic
from task_3 import configure_login_button_routing


class TestConfigureLoginButtonRouting(unittest.TestCase):
    """Test suite for configure_login_button_routing function"""
    
    @patch('task_3.anthropic.Anthropic')
    @patch('builtins.print')
    def test_function_calls_anthropic_api(self, mock_print, mock_anthropic_class):
        """Test that the function creates an Anthropic client and calls the API"""
        mock_client = MagicMock()
        mock_anthropic_class.return_value = mock_client
        
        mock_message = MagicMock()
        mock_message.content = [MagicMock(text="Test response")]
        mock_client.messages.create.return_value = mock_message
        
        configure_login_button_routing()
        
        mock_anthropic_class.assert_called_once()
        mock_client.messages.create.assert_called_once()
    
    @patch('task_3.anthropic.Anthropic')
    @patch('builtins.print')
    def test_correct_model_used(self, mock_print, mock_anthropic_class):
        """Test that the correct Claude model is specified"""
        mock_client = MagicMock()
        mock_anthropic_class.return_value = mock_client
        
        mock_message = MagicMock()
        mock_message.content = [MagicMock(text="Test response")]
        mock_client.messages.create.return_value = mock_message
        
        configure_login_button_routing()
        
        call_kwargs = mock_client.messages.create.call_args[1]
        self.assertEqual(call_kwargs['model'], 'claude-3-5-sonnet-20241022')
    
    @patch('task_3.anthropic.Anthropic')
    @patch('builtins.print')
    def test_max_tokens_set(self, mock_print, mock_anthropic_class):
        """Test that max_tokens parameter is set"""
        mock_client = MagicMock()
        mock_anthropic_class.return_value = mock_client
        
        mock_message = MagicMock()
        mock_message.content = [MagicMock(text="Test response")]
        mock_client.messages.create.return_value = mock_message
        
        configure_login_button_routing()
        
        call_kwargs = mock_client.messages.create.call_args[1]
        self.assertEqual(call_kwargs['max_tokens'], 2048)
    
    @patch('task_3.anthropic.Anthropic')
    @patch('builtins.print')
    def test_prompt_contains_login_configuration(self, mock_print, mock_anthropic_class):
        """Test that the prompt mentions login button routing"""
        mock_client = MagicMock()
        mock_anthropic_class.return_value = mock_client
        
        mock_message = MagicMock()
        mock_message.content = [MagicMock(text="Test response")]
        mock_client.messages.create.return_value = mock_message
        
        configure_login_button_routing()
        
        call_kwargs = mock_client.messages.create.call_args[1]
        messages = call_kwargs['messages']
        prompt_text = messages[0]['content']
        
        self.assertIn('login', prompt_text.lower())
        self.assertIn('routing', prompt_text.lower())
    
    @patch('task_3.anthropic.Anthropic')
    @patch('builtins.print')
    def test_user_role_in_message(self, mock_print, mock_anthropic_class):
        """Test that message has correct user role"""
        mock_client = MagicMock()
        mock_anthropic_class.return_value = mock_client
        
        mock_message = MagicMock()
        mock_message.content = [MagicMock(