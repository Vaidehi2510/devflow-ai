```python
import unittest
from unittest.mock import patch, MagicMock
from flask import Flask
from task_3 import app, LoginForm, validate_input


class TestValidateInput(unittest.TestCase):
    """Test cases for the validate_input function."""
    
    def test_validate_input_valid_username(self):
        """Test validation with valid username format."""
        self.assertTrue(validate_input('user123', 'username'))
        self.assertTrue(validate_input('user_name', 'username'))
        self.assertTrue(validate_input('user.name', 'username'))
        self.assertTrue(validate_input('user-name', 'username'))
        self.assertTrue(validate_input('User123', 'username'))
    
    def test_validate_input_invalid_username(self):
        """Test validation with invalid username format."""
        self.assertFalse(validate_input('user@name', 'username'))
        self.assertFalse(validate_input('user name', 'username'))
        self.assertFalse(validate_input('user#name', 'username'))
        self.assertFalse(validate_input('user$name', 'username'))
        self.assertFalse(validate_input('user!name', 'username'))
    
    def test_validate_input_default_field_type(self):
        """Test validation with default field type."""
        self.assertTrue(validate_input('user123'))
    
    def test_validate_input_empty_string(self):
        """Test validation with empty string."""
        self.assertTrue(validate_input('', 'username'))
    
    def test_validate_input_special_characters(self):
        """Test validation rejects special characters."""
        self.assertFalse(validate_input('user<name>', 'username'))
        self.assertFalse(validate_input('user&name', 'username'))
        self.assertFalse(validate_input('user*name', 'username'))


class TestHomeRoute(unittest.TestCase):
    """Test cases for the home route."""
    
    def setUp(self):
        """Set up test client."""
        self.app = app
        self.app.config['TESTING'] = True
        self.client = self.app.test_client()
    
    def test_home_route_returns_200(self):
        """Test that home route returns 200 status code."""
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
    
    def test_home_route_contains_welcome_text(self):
        """Test that home page contains welcome text."""
        response = self.client.get('/')
        self.assertIn(b'Welcome to Our Application', response.data)
    
    def test_home_route_contains_login_button(self):
        """Test that home page contains login button."""
        response = self.client.get('/')
        self.assertIn(b'Go to Login', response.data)
    
    def test_home_route_contains_navigation_script(self):
        """Test that home page contains navigation script."""
        response = self.client.get('/')
        self.assertIn(b'navigateToLogin', response.data)
    
    def test_home_route_html_structure(self):
        """Test that home page has proper HTML structure."""
        response = self.client.get('/')
        self.assertIn(b'<!DOCTYPE html>', response.data)
        self.assertIn(b'</html>', response.data)


class TestLoginRoute(unittest.TestCase):
    """Test cases for the login route."""
    
    def setUp(self):
        """Set up test client."""
        self.app = app
        self.app.config['TESTING'] = True
        self.app.config['WTF_CSRF_ENABLED'] = False
        self.client = self.app.test_client()
    
    def test_login_route_get_returns_200(self):
        """Test that login route GET returns 200 status code."""
        response = self.client.get('/login')
        self.assertEqual(response.status_code, 200)
    
    def test_login_route_get