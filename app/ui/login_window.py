from app.ui.admin_dashboard import AdminDashboard
from app.ui.reception_dashboard import ReceptionDashboard
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QMessageBox,
    QFrame,
)

from PySide6.QtCore import Qt

from app.services.auth_service import authenticate_user


class LoginWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Gym Management System")
        self.setFixedSize(420, 500)

        self.setup_ui()

    def setup_ui(self):

        # Main layout
        layout = QVBoxLayout()
        layout.setContentsMargins(50, 40, 50, 40)
        layout.setSpacing(15)

        # Title
        title = QLabel("GYM MANAGEMENT")
        title.setAlignment(Qt.AlignCenter)

        title.setStyleSheet("""
            font-size: 26px;
            font-weight: bold;
        """)

        layout.addWidget(title)

        # Subtitle
        subtitle = QLabel("Admin & Reception Login")
        subtitle.setAlignment(Qt.AlignCenter)

        subtitle.setStyleSheet("""
            font-size: 14px;
            color: #666666;
        """)

        layout.addWidget(subtitle)

        layout.addSpacing(20)

        # Username
        username_label = QLabel("Username")

        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Enter username")

        layout.addWidget(username_label)
        layout.addWidget(self.username_input)

        # Password
        password_label = QLabel("Password")

        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Enter password")

        self.password_input.setEchoMode(
            QLineEdit.Password
        )

        layout.addWidget(password_label)
        layout.addWidget(self.password_input)

        layout.addSpacing(15)

        # Login button
        login_button = QPushButton("Login")

        login_button.setFixedHeight(45)

        login_button.clicked.connect(
            self.login
        )

        layout.addWidget(login_button)

        # Enter key support
        self.password_input.returnPressed.connect(
            self.login
        )

        layout.addStretch()

        # Footer
        footer = QLabel(
            "Gym Management System"
        )

        footer.setAlignment(Qt.AlignCenter)

        footer.setStyleSheet("""
            color: #888888;
            font-size: 12px;
        """)

        layout.addWidget(footer)

        self.setLayout(layout)

    def login(self):

        username = self.username_input.text().strip()
        password = self.password_input.text()

        if not username or not password:

            QMessageBox.warning(
                self,
                "Login",
                "Please enter username and password."
            )

            return

        user = authenticate_user(
            username,
            password
        )

        if user:

            if user.role == "Admin":

                self.dashboard = AdminDashboard(user)

            elif user.role == "Receptionist":

                self.dashboard = ReceptionDashboard(user)

            else:

                QMessageBox.critical(
                    self,
                    "Error",
                    "Invalid user role."
                )

                return

            self.dashboard.show()

            self.close()

        else:

            QMessageBox.critical(
                self,
                "Login Failed",
                "Invalid username or password."
            )