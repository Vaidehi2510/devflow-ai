```python
import unittest
from unittest.mock import patch
from task_2 import app


class TestTask2Flask(unittest.TestCase):
    
    def setUp(self):
        """Set up test client for Flask app"""
        self.app = app
        self.client = self.app.test_client()
        self.app.config['TESTING'] = True
    
    def test_app_exists(self):
        """Test that Flask app is properly initialized"""
        self.assertIsNotNone(self.app)
    
    def test_app_is_testing(self):
        """Test that app is in testing mode"""
        self.assertTrue(self.app.config['TESTING'])
    
    def test_homepage_route_exists(self):
        """Test that homepage route is accessible"""
        response = self.client.get('/')
        self.assertIn(response.status_code, [200, 404])
    
    def test_homepage_returns_200(self):
        """Test that homepage returns 200 status code"""
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
    
    def test_homepage_content_type(self):
        """Test that homepage returns HTML content"""
        response = self.client.get('/')
        self.assertIn('text/html', response.content_type)
    
    def test_homepage_contains_html_structure(self):
        """Test that response contains valid HTML structure"""
        response = self.client.get('/')
        self.assertIn(b'<!DOCTYPE html>', response.data)
        self.assertIn(b'<html', response.data)
        self.assertIn(b'</html>', response.data)
    
    def test_homepage_contains_header(self):
        """Test that homepage contains header element"""
        response = self.client.get('/')
        self.assertIn(b'<header>', response.data)
    
    def test_homepage_contains_title(self):
        """Test that homepage has correct title"""
        response = self.client.get('/')
        self.assertIn(b'<title>Home - MyApp</title>', response.data)
    
    def test_homepage_contains_logo(self):
        """Test that homepage contains logo element"""
        response = self.client.get('/')
        self.assertIn(b'logo', response.data.lower())
    
    def test_homepage_contains_login_button(self):
        """Test that homepage contains login button"""
        response = self.client.get('/')
        self.assertIn(b'login', response.data.lower())
    
    def test_homepage_contains_nav_element(self):
        """Test that homepage contains navigation element"""
        response = self.client.get('/')
        self.assertIn(b'<nav>', response.data)
    
    def test_homepage_contains_main_element(self):
        """Test that homepage contains main element"""
        response = self.client.get('/')
        self.assertIn(b'<main>', response.data)
    
    def test_homepage_contains_hero_section(self):
        """Test that homepage contains hero section"""
        response = self.client.get('/')
        self.assertIn(b'hero', response.data.lower())
    
    def test_homepage_contains_css_styling(self):
        """Test that homepage includes CSS styles"""
        response = self.client.get('/')
        self.assertIn(b'<style>', response.data)
        self.assertIn(b'</style>', response.data)
    
    def test_homepage_contains_button_classes(self):
        """Test that homepage contains button styling classes"""
        response = self.client.get('/')
        self.assertIn(b'login-btn', response.data)
    
    def test_homepage_meta_charset(self):
        """Test that homepage has charset meta tag"""
        response = self.client.get('/')
        self.assertIn(b'charset=UTF-8', response.data)
    
    def test_homepage_meta_viewport(self):
        """Test that homepage has viewport meta tag"""
        response = self.client.get('/')
        self.assertIn(b