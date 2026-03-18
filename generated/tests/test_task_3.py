```python
import unittest
from task_3 import app
import os


class TestFlaskApp(unittest.TestCase):
    
    def setUp(self):
        self.app = app
        self.app.config['TESTING'] = True
        self.client = self.app.test_client()
        self.app_context = self.app.app_context()
        self.app_context.push()
    
    def tearDown(self):
        self.app_context.pop()
    
    def test_homepage_status_code(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
    
    def test_homepage_renders_template(self):
        response = self.client.get('/')
        self.assertIn(b'Welcome to Our Application', response.data)
    
    def test_login_get_status_code(self):
        response = self.client.get('/login')
        self.assertEqual(response.status_code, 200)
    
    def test_login_get_renders_template(self):
        response = self.client.get('/login')
        self.assertIn(b'Login', response.data)
    
    def test_login_post_valid_credentials(self):
        response = self.client.post('/login', data={
            'username': 'testuser',
            'password': 'testpass'
        }, follow_redirects=False)
        self.assertEqual(response.status_code, 302)
        self.assertIn('/dashboard', response.location)
    
    def test_login_post_missing_username(self):
        response = self.client.post('/login', data={
            'username': '',
            'password': 'testpass'
        })
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Invalid credentials', response.data)
    
    def test_login_post_missing_password(self):
        response = self.client.post('/login', data={
            'username': 'testuser',
            'password': ''
        })
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Invalid credentials', response.data)
    
    def test_login_post_missing_both(self):
        response = self.client.post('/login', data={
            'username': '',
            'password': ''
        })
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Invalid credentials', response.data)
    
    def test_login_post_sets_session(self):
        with self.client:
            self.client.post('/login', data={
                'username': 'testuser',
                'password': 'testpass'
            })
            from flask import session
            self.assertEqual(session['username'], 'testuser')
    
    def test_dashboard_without_session(self):
        response = self.client.get('/dashboard', follow_redirects=False)
        self.assertEqual(response.status_code, 302)
        self.assertIn('/login', response.location)
    
    def test_dashboard_with_session(self):
        with self.client:
            self.client.post('/login', data={
                'username': 'testuser',
                'password': 'testpass'
            })
            response = self.client.get('/dashboard')
            self.assertEqual(response.status_code, 200)
            self.assertIn(b'testuser', response.data)
    
    def test_dashboard_displays_username(self):
        with self.client:
            self.client.post('/login', data={
                'username': 'john_doe',
                'password': 'password123'
            })
            response = self.client.get('/dashboard')
            self.assertIn(b'john_doe', response.data)
    
    def test_logout_clears_session(self):
        with self.client:
            self.client.post('/login', data={
                'username': 'testuser',
                'password': 'testpass'
            })
            self.client.get('/logout')
            from flask import session
            self