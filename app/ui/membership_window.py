from datetime import date

from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QFormLayout,
    QComboBox,
    QDateEdit,
    QMessageBox,
    QTableWidget,
    QTableWidgetItem,
)

from PySide6.QtCore import QDate

from app.services.membership_service import (
    get_members,
    get_membership_plans,
    create_membership,
    get_all_memberships,
)

from app.ui.member_membership_window import (
    MemberMembershipWindow,
)

class MembershipWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle(
            "Membership Management"
        )

        self.setMinimumSize(600, 450)

        self.setup_ui()
        self.load_members()
        self.load_plans()
        self.load_memberships()

    def setup_ui(self):

        main_layout = QVBoxLayout()

        title = QLabel(
            "Membership Management"
        )

        title.setStyleSheet("""
            font-size: 26px;
            font-weight: bold;
        """)

        main_layout.addWidget(title)

        form_layout = QFormLayout()

        # Member
        self.member_combo = QComboBox()

        form_layout.addRow(
            "Member:",
            self.member_combo
        )

        # Plan
        self.plan_combo = QComboBox()

        form_layout.addRow(
            "Membership Plan:",
            self.plan_combo
        )

        # Start date
        self.start_date = QDateEdit()

        self.start_date.setCalendarPopup(True)

        self.start_date.setDate(
            QDate.currentDate()
        )

        form_layout.addRow(
            "Start Date:",
            self.start_date
        )

        main_layout.addLayout(
            form_layout
        )

        self.end_date_label = QLabel("End Date: --")

        self.end_date_label.setStyleSheet("""
            font-size: 14px;
            font-weight: bold;
        """)

        main_layout.addWidget(
            self.end_date_label
        )

        # Create membership button
        create_button = QPushButton(
            "Create Membership"
        )

        create_button.setMinimumHeight(45)

        create_button.clicked.connect(
            self.create_membership
        )

        main_layout.addWidget(
            create_button
        )

        main_layout.addStretch()

        self.setLayout(main_layout)

        self.setLayout(main_layout)

        self.plan_combo.currentIndexChanged.connect(
            self.calculate_end_date
        )

        self.start_date.dateChanged.connect(
            self.calculate_end_date
        )

        # -------------------------
        # Membership List
        # -------------------------

        self.membership_table = QTableWidget()

        self.membership_table.setColumnCount(6)

        self.membership_table.setHorizontalHeaderLabels([
            "ID",
            "Member",
            "Plan",
            "Start Date",
            "End Date",
            "Status",
        ])

        self.membership_table.setEditTriggers(
            QTableWidget.NoEditTriggers
        )

        self.membership_table.setSelectionBehavior(
            QTableWidget.SelectRows
        )

        main_layout.addWidget(
            self.membership_table
        )

    def load_members(self):

        members = get_members()

        self.member_combo.clear()

        for member in members:

            self.member_combo.addItem(
                f"{member.name} - {member.phone}",
                member.member_id
            )

    def load_plans(self):

        plans = get_membership_plans()

        self.plan_combo.clear()

        for plan in plans:

            self.plan_combo.addItem(
                f"{plan.plan_name} - ₹{plan.price}",
                plan
            )

        self.calculate_end_date()

    def create_membership(self):

        if self.member_combo.count() == 0:

            QMessageBox.warning(
                self,
                "Membership",
                "No active members available."
            )

            return

        if self.plan_combo.count() == 0:

            QMessageBox.warning(
                self,
                "Membership",
                "No membership plans available."
            )

            return

        member_id = self.member_combo.currentData()
        plan = self.plan_combo.currentData()

        if plan is None:
            return

        plan_id = plan.plan_id

        qdate = self.start_date.date()

        start_date = date(
            qdate.year(),
            qdate.month(),
            qdate.day()
        )

        membership, message = create_membership(
            member_id,
            plan_id,
            start_date
        )

        if membership:

            QMessageBox.information(
                self,
                "Success",
                (
                    f"Membership created successfully!\n\n"
                    f"Start Date: {membership.start_date}\n"
                    f"End Date: {membership.end_date}"
                )
            )

        else:

            QMessageBox.warning(
                self,
                "Error",
                message
            )

    def calculate_end_date(self):

        if self.plan_combo.count() == 0:
            return

        plan = self.plan_combo.currentData()

        if plan is None:
            return

        start_date = self.start_date.date()

        end_date = start_date.addMonths(
            plan.duration_months
        )

        self.end_date_label.setText(
            f"End Date: {end_date.toString('dd-MM-yyyy')}"
        )

    def load_memberships(self):

        memberships = get_all_memberships()

        self.membership_table.setRowCount(
            len(memberships)
        )

        for row, membership in enumerate(memberships):

            self.membership_table.setItem(
                row,
                0,
                QTableWidgetItem(
                    str(membership.membership_id)
                )
            )

            self.membership_table.setItem(
                row,
                1,
                QTableWidgetItem(
                    membership.member.name
                )
            )

            self.membership_table.setItem(
                row,
                2,
                QTableWidgetItem(
                    membership.plan.plan_name
                )
            )

            self.membership_table.setItem(
                row,
                3,
                QTableWidgetItem(
                    str(membership.start_date)
                )
            )

            self.membership_table.setItem(
                row,
                4,
                QTableWidgetItem(
                    str(membership.end_date)
                )
            )

            self.membership_table.setItem(
                row,
                5,
                QTableWidgetItem(
                    membership.status
                )
            )

        self.membership_table.resizeColumnsToContents()