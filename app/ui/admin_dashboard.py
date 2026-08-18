from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
)

from PySide6.QtCore import Qt

from app.ui.membership_window import MembershipWindow
from app.ui.member_window import MemberWindow


class AdminDashboard(QWidget):

    def __init__(self, user):
        super().__init__()

        self.user = user

        self.setWindowTitle(
            "Gym Management - Admin"
        )

        self.setMinimumSize(900, 600)

        self.setup_ui()

    def setup_ui(self):

        main_layout = QVBoxLayout()

        main_layout.setContentsMargins(
            30, 30, 30, 30
        )

        main_layout.setSpacing(20)

        # -------------------------
        # Header
        # -------------------------

        header_layout = QHBoxLayout()

        title = QLabel(
            "Admin Dashboard"
        )

        title.setStyleSheet("""
            font-size: 28px;
            font-weight: bold;
        """)

        welcome = QLabel(
            f"Welcome, {self.user.username}"
        )

        welcome.setAlignment(
            Qt.AlignRight
        )

        header_layout.addWidget(title)
        header_layout.addStretch()
        header_layout.addWidget(welcome)

        main_layout.addLayout(header_layout)

        # -------------------------
        # Member Management
        # -------------------------

        members_button = QPushButton(
            "Member Management"
        )

        members_button.setMinimumHeight(50)

        members_button.clicked.connect(
            self.open_members
        )

        main_layout.addWidget(
            members_button
        )

        # -------------------------
        # Membership Plans
        # -------------------------

        plans_button = QPushButton(
            "Membership Plans"
        )

        plans_button.setMinimumHeight(50)

        plans_button.clicked.connect(
            self.open_memberships
        )

        main_layout.addWidget(
            plans_button
        )

        # -------------------------
        # Payments
        # -------------------------

        payment_button = QPushButton(
            "Payments"
        )

        payment_button.setMinimumHeight(50)

        main_layout.addWidget(
            payment_button
        )

        # -------------------------
        # User Management
        # -------------------------

        users_button = QPushButton(
            "User Management"
        )

        users_button.setMinimumHeight(50)

        main_layout.addWidget(
            users_button
        )

        main_layout.addStretch()

        self.setLayout(main_layout)

    # -------------------------
    # Open Members
    # -------------------------

    def open_members(self):

        self.member_window = MemberWindow()

        self.member_window.show()

    # -------------------------
    # Open Memberships
    # -------------------------

    def open_memberships(self):

        self.membership_window = MembershipWindow()

        self.membership_window.show()