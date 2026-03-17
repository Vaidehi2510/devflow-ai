import tkinter as tk
from tkinter import messagebox

class LoginButton:
    def __init__(self, parent, on_click=None, width=15, height=2):
        self.parent = parent
        self.on_click = on_click
        self.button = tk.Button(
            parent,
            text="Login",
            width=width,
            height=height,
            bg="#007BFF",
            fg="white",
            font=("Arial", 12, "bold"),
            cursor="hand2",
            activebackground="#0056b3",
            activeforeground="white",
            relief=tk.RAISED,
            bd=2,
            command=self._handle_click
        )
    
    def _handle_click(self):
        if self.on_click:
            self.on_click()
        else:
            messagebox.showinfo("Login", "Login button clicked!")
    
    def pack(self, **kwargs):
        self.button.pack(**kwargs)
    
    def grid(self, **kwargs):
        self.button.grid(**kwargs)
    
    def set_enabled(self, enabled):
        state = tk.NORMAL if enabled else tk.DISABLED
        self.button.config(state=state)

if __name__ == "__main__":
    root = tk.Tk()
    root.title("Login Button Component")
    root.geometry("300x150")
    
    def handle_login():
        messagebox.showinfo("Success", "Login successful!")
    
    login_btn = LoginButton(root, on_click=handle_login)
    login_btn.pack(pady=20)
    
    root.mainloop()