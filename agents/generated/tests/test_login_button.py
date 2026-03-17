import unittest
from unittest.mock import Mock, patch, MagicMock
import tkinter as tk
from tkinter import messagebox
from login_button import LoginButton


class TestLoginButton(unittest.TestCase):
    
    def setUp(self):
        self.root = tk.Tk()
    
    def tearDown(self):
        self.root.destroy()
    
    def test_init_default_parameters(self):
        login_btn = LoginButton(self.root)
        self.assertEqual(login_btn.parent, self.root)
        self.assertIsNone(login_btn.on_click)
        self.assertIsNotNone(login_btn.button)
    
    def test_init_with_custom_on_click(self):
        callback = Mock()
        login_btn = LoginButton(self.root, on_click=callback)
        self.assertEqual(login_btn.on_click, callback)
    
    def test_init_with_custom_dimensions(self):
        login_btn = LoginButton(self.root, width=20, height=3)
        button_config = login_btn.button.config()
        self.assertEqual(button_config['width'][4], 20)
        self.assertEqual(button_config['height'][4], 3)
    
    def test_button_appearance(self):
        login_btn = LoginButton(self.root)
        button_config = login_btn.button.config()
        self.assertEqual(button_config['text'][4], "Login")
        self.assertEqual(button_config['bg'][4], "#007BFF")
        self.assertEqual(button_config['fg'][4], "white")
        self.assertEqual(button_config['font'][4], ("Arial", 12, "bold"))
        self.assertEqual(button_config['cursor'][4], "hand2")
        self.assertEqual(button_config['activebackground'][4], "#0056b3")
        self.assertEqual(button_config['activeforeground'][4], "white")
        self.assertEqual(button_config['relief'][4], tk.RAISED)
        self.assertEqual(button_config['bd'][4], 2)
    
    def test_handle_click_with_callback(self):
        callback = Mock()
        login_btn = LoginButton(self.root, on_click=callback)
        login_btn._handle_click()
        callback.assert_called_once()
    
    @patch('login_button.messagebox.showinfo')
    def test_handle_click_without_callback(self, mock_showinfo):
        login_btn = LoginButton(self.root)
        login_btn._handle_click()
        mock_showinfo.assert_called_once_with("Login", "Login button clicked!")
    
    def test_pack_method(self):
        login_btn = LoginButton(self.root)
        login_btn.pack(pady=20)
        button_info = login_btn.button.pack_info()
        self.assertEqual(button_info['pady'], 20)
    
    def test_pack_method_with_multiple_kwargs(self):
        login_btn = LoginButton(self.root)
        login_btn.pack(side=tk.LEFT, padx=10, pady=20)
        button_info = login_btn.button.pack_info()
        self.assertEqual(button_info['side'], tk.LEFT)
        self.assertEqual(button_info['padx'], 10)
        self.assertEqual(button_info['pady'], 20)
    
    def test_grid_method(self):
        login_btn = LoginButton(self.root)
        login_btn.grid(row=0, column=0, padx=10, pady=10)
        button_info = login_btn.button.grid_info()
        self.assertEqual(button_info['row'], 0)
        self.assertEqual(button_info['column'], 0)
        self.assertEqual(button_info['padx'], 10)
        self.assertEqual(button_info['pady'], 10)
    
    def test_set_enabled_true(self):
        login_btn = LoginButton(self.root)
        login_btn.set_enabled(True)
        button_