```python
import html
import re
from dataclasses import dataclass
from typing import Optional, Callable


@dataclass
class LoginButton:
    """A reusable login button component with styling, hover states, and accessibility."""
    
    text: str = "Login"
    onclick: Optional[Callable] = None
    disabled: bool = False
    loading: bool = False
    aria_label: str = "Login to your account"
    class_name: str = "login-button"
    width: str = "100%"
    height: str = "44px"
    
    def __post_init__(self):
        """Validate width and height attributes."""
        if not re.match(r'^(\d+(%|px|em|rem|vh|vw))$|^100%$', self.width):
            raise ValueError(f"Invalid width format: {self.width}")
        if not re.match(r'^(\d+(%|px|em|rem|vh|vw))$', self.height):
            raise ValueError(f"Invalid height format: {self.height}")
    
    def render(self) -> str:
        """Render the button as HTML with appropriate styling and attributes."""
        base_styles = self._get_base_styles()
        hover_styles = self._get_hover_styles()
        disabled_styles = self._get_disabled_styles() if self.disabled else ""
        loading_styles = self._get_loading_styles() if self.loading else ""
        
        button_text = "Logging in..." if self.loading else self.text
        disabled_attr = "disabled" if self.disabled or self.loading else ""
        
        escaped_class_name = html.escape(self.class_name)
        
        style_content = f"""
        <style>
            .{escaped_class_name} {{
                {base_styles}
            }}
            .{escaped_class_name}:hover:not(:disabled) {{
                {hover_styles}
            }}
            .{escaped_class_name}:disabled {{
                {disabled_styles}
            }}
            {'.{escaped_class_name}.loading {{' + loading_styles + '}' if self.loading else ''}
            .{escaped_class_name}:focus {{
                outline: 2px solid #4A90E2;
                outline-offset: 2px;
            }}
            .{escaped_class_name}:active:not(:disabled) {{
                transform: scale(0.98);
                box-shadow: 0 2px 8px rgba(0, 0, 0, 0.15);
            }}
        </style>
        """
        
        onclick_handler = ""
        
        escaped_aria_label = html.escape(self.aria_label)
        escaped_button_text = html.escape(button_text)
        
        html_content = f"""
        {style_content}
        <button 
            class="{escaped_class_name}"
            aria-label="{escaped_aria_label}"
            {disabled_attr}
            {onclick_handler}
            type="button"
        >
            {escaped_button_text}
        </button>
        """
        
        return html_content
    
    def _get_base_styles(self) -> str:
        """Get base button styles."""
        return f"""
            width: {self.width};
            height: {self.height};
            padding: 12px 24px;
            font-size: 16px;
            font-weight: 600;
            color: white;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            border: none;
            border-radius: 8px;
            cursor: pointer;
            transition: all 0.3s ease;
            box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
            letter-spacing: 0.5px;
        """
    
    def _get_hover_styles(self) -> str