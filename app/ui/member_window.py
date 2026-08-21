from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QTableWidget,
    QTableWidgetItem,
    QMessageBox,
    QComboBox,
    QFormLayout,
)

from app.services.member_service import (
    add_member,
    get_members,
)

from app.ui.member_membership_window import (
    MemberMembershipWindow,
)
class MemberWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Member Management")
        self.setMinimumSize(1000, 650)

        self.setup_ui()
        self.load_members()

    def setup_ui(self):

        main_layout = QVBoxLayout()

        title = QLabel("Member Management")

        title.setStyleSheet("""
            font-size: 26px;
            font-weight: bold;
        """)

        main_layout.addWidget(title)

        # -------------------------
        # Member form
        # -------------------------

        form_layout = QFormLayout()

        self.name_input = QLineEdit()
        self.phone_input = QLineEdit()

        self.gender_input = QComboBox()

        self.gender_input.addItems([
            "Select",
            "Male",
            "Female",
            "Other"
        ])

        self.emergency_name_input = QLineEdit()
        self.emergency_phone_input = QLineEdit()

        form_layout.addRow(
            "Name:",
            self.name_input
        )

        form_layout.addRow(
            "Phone:",
            self.phone_input
        )

        form_layout.addRow(
            "Gender:",
            self.gender_input
        )

        form_layout.addRow(
            "Emergency Contact:",
            self.emergency_name_input
        )

        form_layout.addRow(
            "Emergency Phone:",
            self.emergency_phone_input
        )

        main_layout.addLayout(form_layout)

        # Add button

        add_button = QPushButton(
            "Add Member"
        )

        add_button.clicked.connect(
            self.add_member
        )

        main_layout.addWidget(add_button)

        # -------------------------
        # Search
        # -------------------------

        search_layout = QHBoxLayout()

        self.search_input = QLineEdit()

        self.search_input.setPlaceholderText(
            "Search by name or phone..."
        )

        search_button = QPushButton(
            "Search"
        )

        search_button.clicked.connect(
            self.load_members
        )

        clear_button = QPushButton(
            "Clear"
        )

        clear_button.clicked.connect(
            self.clear_search
        )

        search_layout.addWidget(
            self.search_input
        )

        search_layout.addWidget(
            search_button
        )

        search_layout.addWidget(
            clear_button
        )

        main_layout.addLayout(search_layout)

        # -------------------------
        # Members table
        # -------------------------

        self.table = QTableWidget()

        self.table.setColumnCount(7)

        self.table.setHorizontalHeaderLabels([
            "ID",
            "Name",
            "Phone",
            "Gender",
            "Emergency Contact",
            "Join Date",
            "Status",
        ])

        self.table.setEditTriggers(
            QTableWidget.NoEditTriggers
        )

        self.table.setSelectionBehavior(
            QTableWidget.SelectRows
        )

        self.table.cellDoubleClicked.connect(
            self.open_membership_history
        )

        main_layout.addWidget(self.table)

        self.setLayout(main_layout)

    def add_member(self):

        name = self.name_input.text().strip()
        phone = self.phone_input.text().strip()

        gender = self.gender_input.currentText()

        emergency_name = (
            self.emergency_name_input
            .text()
            .strip()
        )

        emergency_phone = (
            self.emergency_phone_input
            .text()
            .strip()
        )

        if not name or not phone:

            QMessageBox.warning(
                self,
                "Validation",
                "Name and phone are required."
            )

            return

        if gender == "Select":
            gender = None

        member, message = add_member(
            name=name,
            phone=phone,
            gender=gender,
            emergency_contact_name=emergency_name or None,
            emergency_contact_phone=emergency_phone or None,
        )

        if member:

            QMessageBox.information(
                self,
                "Success",
                message
            )

            self.clear_form()
            self.load_members()

        else:

            QMessageBox.warning(
                self,
                "Error",
                message
            )

    def load_members(self):

        search_text = (
            self.search_input.text().strip()
        )

        members = get_members(search_text)

        self.table.setRowCount(
            len(members)
        )

        for row, member in enumerate(members):

            self.table.setItem(
                row,
                0,
                QTableWidgetItem(
                    str(member.member_id)
                )
            )

            self.table.setItem(
                row,
                1,
                QTableWidgetItem(
                    member.name
                )
            )

            self.table.setItem(
                row,
                2,
                QTableWidgetItem(
                    member.phone
                )
            )

            self.table.setItem(
                row,
                3,
                QTableWidgetItem(
                    member.gender or ""
                )
            )

            self.table.setItem(
                row,
                4,
                QTableWidgetItem(
                    member.emergency_contact_name or ""
                )
            )

            self.table.setItem(
                row,
                5,
                QTableWidgetItem(
                    str(member.join_date)
                )
            )

            self.table.setItem(
                row,
                6,
                QTableWidgetItem(
                    member.status
                )
            )

        self.table.resizeColumnsToContents()

    def clear_form(self):

        self.name_input.clear()
        self.phone_input.clear()
        self.gender_input.setCurrentIndex(0)
        self.emergency_name_input.clear()
        self.emergency_phone_input.clear()

    def clear_search(self):

        self.search_input.clear()
        self.load_members()

    def open_membership_history(self, row, column):

        member_id_item = self.table.item(row, 0)

        if member_id_item is None:
            return

        member_id = int(
            member_id_item.text()
        )

        members = get_members()

        member = next(
            (
                member
                for member in members
                if member.member_id == member_id
            ),
            None
        )

        if member is None:
            QMessageBox.warning(
                self,
                "Member",
                "Member not found."
            )
            return

        self.membership_history_window = (
            MemberMembershipWindow(member)
        )

        self.membership_history_window.show()