# ui/login_window.py
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QLineEdit, QPushButton, QMessageBox
)
from models import login_user, register_user
from ui.main_window import MainWindow

class LoginWindow(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Login - Expense Tracker")
        self.setFixedSize(500, 300)

        # Layout
        layout = QVBoxLayout()

        # Username
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Enter Username")
        layout.addWidget(QLabel("Username:"))
        layout.addWidget(self.username_input)

        # Password
        self.password_input = QLineEdit()
        self.password_input.setEchoMode(QLineEdit.Password)
        self.password_input.setPlaceholderText("Enter Password")
        layout.addWidget(QLabel("Password:"))
        layout.addWidget(self.password_input)

        # Buttons Row
        btn_layout = QHBoxLayout()

        # Common green style
        green_style = "background-color: #4CAF50; color: white; font-weight: bold; border-radius: 6px; padding: 6px;"

        # Login
        self.login_btn = QPushButton("Login")
        self.login_btn.clicked.connect(self.handle_login)
        self.login_btn.setStyleSheet(green_style)

        # Register
        self.register_btn = QPushButton("Register")
        self.register_btn.clicked.connect(self.handle_register)
        self.register_btn.setStyleSheet(green_style)

        # Logout
        self.logout_btn = QPushButton("Logout")
        self.logout_btn.clicked.connect(self.handle_logout)
        self.logout_btn.setStyleSheet(green_style)

        # Fullscreen Toggle
        self.fullscreen_btn = QPushButton("[]")
        self.fullscreen_btn.clicked.connect(self.toggle_fullscreen)
        self.fullscreen_btn.setStyleSheet(green_style)

        # Add buttons to row
        btn_layout.addWidget(self.login_btn)
        btn_layout.addWidget(self.register_btn)
        btn_layout.addWidget(self.logout_btn)
        btn_layout.addWidget(self.fullscreen_btn)

        layout.addLayout(btn_layout)
        self.setLayout(layout)

        # Track fullscreen state
        self.is_fullscreen = False

    def handle_login(self):
        username = self.username_input.text().strip()
        password = self.password_input.text().strip()

        if not username or not password:
            QMessageBox.warning(self, "Error", "Please enter both username and password.")
            return

        user_id = login_user(username, password)
        if user_id:
            QMessageBox.information(self, "Success", f"Welcome {username}!")
            self.open_main_window(user_id)
        else:
            QMessageBox.warning(self, "Failed", "Invalid username or password.")

    def handle_register(self):
        username = self.username_input.text().strip()
        password = self.password_input.text().strip()

        if not username or not password:
            QMessageBox.warning(self, "Error", "Please enter both username and password.")
            return

        success = register_user(username, password)
        if success:
            QMessageBox.information(self, "Registered", "User registered successfully. You can now login.")
        else:
            QMessageBox.warning(self, "Failed", "Username already exists.")

    def handle_logout(self):
        """Logout user and clear fields."""
        self.username_input.clear()
        self.password_input.clear()
        QMessageBox.information(self, "Logout", "You have been logged out.")

    def toggle_fullscreen(self):
        """Toggle fullscreen mode."""
        if self.is_fullscreen:
            self.showNormal()
            self.is_fullscreen = False
        else:
            self.showFullScreen()
            self.is_fullscreen = True

    def open_main_window(self, user_id):
        self.main_window = MainWindow(user_id)
        self.main_window.show()
        self.close()