import tkinter as tk
from tkinter import ttk
import tkinter.font as tkFont


class LoginButton(tk.Button):
    """A login button component with styling, hover states, and accessibility."""
    
    def __init__(self, parent, on_click=None, **kwargs):
        self.parent = parent
        self.on_click = on_click
        self.default_bg = "#007bff"
        self.hover_bg = "#0056b3"
        self.active_bg = "#004085"
        self.text_color = "#ffffff"
        self.focus_color = "#80bdff"
        
        button_font = tkFont.Font(family="Segoe UI", size=12, weight="bold")
        
        super().__init__(
            parent,
            text="Login",
            font=button_font,
            bg=self.default_bg,
            fg=self.text_color,
            activebackground=self.active_bg,
            activeforeground=self.text_color,
            relief=tk.FLAT,
            padx=20,
            pady=12,
            cursor="hand2",
            command=self._handle_click,
            highlightthickness=2,
            highlightcolor=self.focus_color,
            highlightbackground=self.focus_color,
            **kwargs
        )
        
        self.bind("<Enter>", self._on_hover)
        self.bind("<Leave>", self._on_leave)
        self.bind("<FocusIn>", self._on_focus)
        self.bind("<FocusOut>", self._on_blur)
        self.bind("<space>", lambda e: self._handle_click())
        self.bind("<Return>", lambda e: self._handle_click())
    
    def _on_hover(self, event=None):
        """Handle hover state."""
        if self["state"] == "normal":
            self.config(bg=self.hover_bg)
    
    def _on_leave(self, event=None):
        """Handle leaving hover state."""
        if self["state"] == "normal":
            self.config(bg=self.default_bg)
    
    def _on_focus(self, event=None):
        """Handle focus for keyboard navigation."""
        self.config(highlightwidth=3)
    
    def _on_blur(self, event=None):
        """Handle blur state."""
        self.config(highlightwidth=2)
    
    def _handle_click(self):
        """Handle button click with callback."""
        if self.on_click:
            self.on_click()
    
    def set_enabled(self, enabled):
        """Enable or disable the button."""
        self.config(state="normal" if enabled else "disabled")


class LoginButtonFrame(tk.Frame):
    """A frame containing the login button with proper layout."""
    
    def __init__(self, parent, on_login=None, **kwargs):
        super().__init__(parent, **kwargs)
        self.config(bg="white", pady=20)
        
        self.login_button = LoginButton(
            self,
            on_click=on_login,
            width=15
        )
        self.login_button.pack(pady=10)
        
        self.button_label = tk.Label(
            self,
            text="Access your account securely",
            font=tkFont.Font(family="Segoe UI", size=9),
            fg="#666666",
            bg="white"
        )
        self.button_label.pack()
    
    def get_button(self):
        """Return the login button component."""
        return self.login_button


def create_demo():
    """Create a demo window showing the login button."""
    root = tk.Tk()
    root.title("Login Button Component")
    root.geometry("400x300")
    root.config(bg="white")
    
    title = tk.Label(
        root,
        text="Homepage Login Component",
        font=tkFont.Font(family="Segoe UI", size=16, weight="bold"),
        bg="white",
        fg="#333333"
    )
    title.pack(pady=