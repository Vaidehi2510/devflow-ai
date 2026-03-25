import json
from enum import Enum
from typing import Optional, Callable, Dict, Any
from dataclasses import dataclass
from datetime import datetime
import os
from cryptography.fernet import Fernet


class AuthStatus(Enum):
    """Authentication status enumeration."""
    UNAUTHENTICATED = "unauthenticated"
    AUTHENTICATING = "authenticating"
    AUTHENTICATED = "authenticated"
    ERROR = "error"


@dataclass
class User:
    """User data model."""
    id: str
    email: str
    username: str
    created_at: str


class TokenManager:
    """Secure token management."""
    
    def __init__(self):
        self._cipher = Fernet(Fernet.generate_key())
    
    def encrypt_token(self, token: str) -> str:
        """Encrypt sensitive token."""
        return self._cipher.encrypt(token.encode()).decode()
    
    def decrypt_token(self, encrypted_token: str) -> str:
        """Decrypt sensitive token."""
        return self._cipher.decrypt(encrypted_token.encode()).decode()


@dataclass
class LoginCredentials:
    """Login credentials model."""
    email: str
    password: str


class AuthenticationFlow:
    """Handles the authentication flow and login navigation."""
    
    def __init__(self):
        self.current_user: Optional[User] = None
        self.auth_status = AuthStatus.UNAUTHENTICATED
        self.error_message: Optional[str] = None
        self._encrypted_token: Optional[str] = None
        self.token_manager = TokenManager()
        self.callbacks: Dict[str, list[Callable]] = {
            "on_auth_start": [],
            "on_auth_success": [],
            "on_auth_error": [],
            "on_logout": []
        }
    
    def register_callback(self, event: str, callback: Callable) -> None:
        """Register a callback for authentication events."""
        if event in self.callbacks:
            self.callbacks[event].append(callback)
    
    def _trigger_callbacks(self, event: str, *args, **kwargs) -> None:
        """Trigger all callbacks registered for an event."""
        for callback in self.callbacks.get(event, []):
            try:
                callback(*args, **kwargs)
            except Exception as e:
                print(f"Error in callback {callback.__name__}: {e}")
    
    def validate_credentials(self, credentials: LoginCredentials) -> bool:
        """Validate login credentials format."""
        if not credentials.email or "@" not in credentials.email:
            self.error_message = "Authentication failed"
            return False
        if not credentials.password or len(credentials.password) < 6:
            self.error_message = "Authentication failed"
            return False
        return True
    
    def authenticate(self, credentials: LoginCredentials) -> bool:
        """
        Perform authentication with provided credentials.
        Calls authentication service.
        """
        self.auth_status = AuthStatus.AUTHENTICATING
        self.error_message = None
        self._trigger_callbacks("on_auth_start", credentials.email)
        
        if not self.validate_credentials(credentials):
            self.auth_status = AuthStatus.ERROR
            self._trigger_callbacks("on_auth_error", self.error_message)
            return False
        
        try:
            user_data = self._call_auth_service(credentials)
            
            if user_data:
                self.current_user = User(
                    id=user_data["id"],
                    email=user_data["email"],
                    username=user_data["username"],
                    created_at=datetime.now().isoformat()
                )
                self._encrypted_token = self.token_manager.encrypt_token(user_data["token"])
                self.auth_status = AuthStatus.AUTHENTICATED
                self._trigger_callbacks("on_auth_success", self.current_user)
                return True
            else:
                self.auth_status = AuthStatus.ERROR
                self.error_message = "Authentication failed"
                self._trigger_callbacks("on_auth_error", self.error_