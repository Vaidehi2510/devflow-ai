```python
import unittest
from unittest.mock import patch, MagicMock, mock_open, call
import anthropic
import os
import tempfile
import shutil
from pathlib import Path
from task_2 import generate_homepage_with_login


class TestGenerateHomepageWithLogin(unittest.TestCase):
    
    def setUp(self):
        """Set up test fixtures."""
        self.mock_html_content = "<html><body><h1>Test Homepage</h1></body></html>"
        self.temp_dir = tempfile.mkdtemp()
        
    def tearDown(self):
        """Clean up test fixtures."""
        if os.path.exists(self.temp_dir):
            shutil.rmtree(self.temp_dir)
    
    @patch('task_2.os.chmod')
    @patch('builtins.open', new_callable=mock_open)
    @patch('task_2.os.makedirs')
    @patch('task_2.anthropic.Anthropic')
    def test_generate_homepage_success(self, mock_anthropic_class, mock_makedirs, 
                                       mock_file, mock_chmod):
        """Test successful HTML generation."""
        mock_client = MagicMock()
        mock_anthropic_class.return_value = mock_client
        
        mock_message = MagicMock()
        mock_message.content = [MagicMock(text=self.mock_html_content)]
        mock_client.messages.create.return_value = mock_message
        
        with patch('task_2.os.path.abspath') as mock_abspath:
            mock_abspath.side_effect = lambda x: x
            result = generate_homepage_with_login()
        
        self.assertEqual(result, self.mock_html_content)
        mock_file.assert_called_once()
        mock_makedirs.assert_called_once()
        mock_chmod.assert_called_once()
    
    @patch('task_2.anthropic.Anthropic')
    def test_api_error_handling(self, mock_anthropic_class):
        """Test API error handling."""
        mock_client = MagicMock()
        mock_anthropic_class.return_value = mock_client
        mock_client.messages.create.side_effect = anthropic.APIError("API Error", None, None)
        
        with self.assertRaises(anthropic.APIError):
            generate_homepage_with_login()
    
    @patch('task_2.anthropic.Anthropic')
    def test_authentication_error_handling(self, mock_anthropic_class):
        """Test authentication error handling."""
        mock_client = MagicMock()
        mock_anthropic_class.return_value = mock_client
        mock_client.messages.create.side_effect = anthropic.AuthenticationError("Auth Error", None, None)
        
        with self.assertRaises(anthropic.AuthenticationError):
            generate_homepage_with_login()
    
    @patch('task_2.anthropic.Anthropic')
    def test_rate_limit_error_handling(self, mock_anthropic_class):
        """Test rate limit error handling."""
        mock_client = MagicMock()
        mock_anthropic_class.return_value = mock_client
        mock_client.messages.create.side_effect = anthropic.RateLimitError("Rate limit", None, None)
        
        with self.assertRaises(anthropic.RateLimitError):
            generate_homepage_with_login()
    
    @patch('task_2.os.chmod')
    @patch('builtins.open', new_callable=mock_open)
    @patch('task_2.os.makedirs')
    @patch('task_2.anthropic.Anthropic')
    def test_invalid_api_response_empty_content(self, mock_anthropic_class, 
                                                 mock_makedirs, mock_file, mock_chmod):
        """Test handling of empty API response content."""
        mock_client = MagicMock()
        mock_anthropic_class.return_value = mock_