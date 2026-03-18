```python
import unittest
from unittest.mock import patch, MagicMock
import anthropic
from task_2 import (
    validate_filename,
    validate_api_response,
    sanitize_code,
    generate_login_button_homepage,
    generate_react_login_button
)


class TestValidateFilename(unittest.TestCase):
    """Test cases for validate_filename function."""
    
    def test_valid_filename(self):
        """Test with valid filenames."""
        result = validate_filename("test.txt")
        self.assertEqual(result, "test.txt")
    
    def test_valid_filename_with_dashes(self):
        """Test with valid filename containing dashes."""
        result = validate_filename("my-file-name.txt")
        self.assertEqual(result, "my-file-name.txt")
    
    def test_valid_filename_with_underscores(self):
        """Test with valid filename containing underscores."""
        result = validate_filename("my_file_name.txt")
        self.assertEqual(result, "my_file_name.txt")
    
    def test_directory_traversal_protection(self):
        """Test that directory traversal is prevented."""
        with self.assertRaises(ValueError) as context:
            validate_filename("../../../etc/passwd")
        self.assertIn("Invalid filename", str(context.exception))
    
    def test_dots_in_path(self):
        """Test that .. in filename is rejected."""
        with self.assertRaises(ValueError):
            validate_filename("file..txt")
    
    def test_absolute_path_stripped(self):
        """Test that absolute paths are stripped to basename."""
        result = validate_filename("/path/to/file.txt")
        self.assertEqual(result, "file.txt")
    
    def test_empty_filename(self):
        """Test that empty filename is rejected."""
        with self.assertRaises(ValueError):
            validate_filename("")
    
    def test_invalid_characters(self):
        """Test that filenames with invalid characters are rejected."""
        with self.assertRaises(ValueError):
            validate_filename("file@name.txt")
    
    def test_invalid_characters_spaces(self):
        """Test that filenames with spaces are rejected."""
        with self.assertRaises(ValueError):
            validate_filename("file name.txt")
    
    def test_special_characters(self):
        """Test that filenames with special characters are rejected."""
        with self.assertRaises(ValueError):
            validate_filename("file<name>.txt")


class TestValidateApiResponse(unittest.TestCase):
    """Test cases for validate_api_response function."""
    
    def test_valid_response(self):
        """Test with valid API response."""
        mock_message = MagicMock()
        mock_content = MagicMock()
        mock_content.text = "Sample text content"
        mock_message.content = [mock_content]
        
        result = validate_api_response(mock_message)
        self.assertEqual(result, "Sample text content")
    
    def test_missing_content_attribute(self):
        """Test response missing content attribute."""
        mock_message = MagicMock(spec=[])
        with self.assertRaises(ValueError) as context:
            validate_api_response(mock_message)
        self.assertIn("missing content", str(context.exception))
    
    def test_empty_content_list(self):
        """Test response with empty content list."""
        mock_message = MagicMock()
        mock_message.content = []
        with self.assertRaises(ValueError) as context:
            validate_api_response(mock_message)
        self.assertIn("empty content", str(context.exception))
    
    def test_missing_text_attribute(self):
        """Test content missing text attribute."""
        mock_message = MagicMock()
        mock_content = MagicMock(spec=[])
        mock_message.content = [mock_content]
        with self.assertRaises(ValueError) as context:
            validate_api_response(mock_message)
        self.assertIn("missing text attribute