from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
    QTableWidget,
    QTableWidgetItem,
)

from app.services.membership_service import (
    get_member_memberships,
)


class MemberMembershipWindow(QWidget):

    def __init__(self, member):
        super().__init__()

        self.member = member

        self.setWindowTitle(
            f"Membership History - {member.name}"
        )

        self.setMinimumSize(700, 500)

        self.setup_ui()
        self.load_memberships()

    def setup_ui(self):

        main_layout = QVBoxLayout()

        title = QLabel(
            f"{self.member.name} - Membership History"
        )

        title.setStyleSheet("""
            font-size: 26px;
            font-weight: bold;
        """)

        main_layout.addWidget(title)

        phone = QLabel(
            f"Phone: {self.member.phone}"
        )

        main_layout.addWidget(phone)

        self.membership_table = QTableWidget()

        self.membership_table.setColumnCount(5)

        self.membership_table.setHorizontalHeaderLabels([
            "Plan",
            "Start Date",
            "End Date",
            "Status",
            "Price",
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

        self.setLayout(main_layout)

    def load_memberships(self):

        memberships = get_member_memberships(
            self.member.member_id
        )

        self.membership_table.setRowCount(
            len(memberships)
        )

        for row, membership in enumerate(memberships):

            self.membership_table.setItem(
                row,
                0,
                QTableWidgetItem(
                    membership.plan.plan_name
                )
            )

            self.membership_table.setItem(
                row,
                1,
                QTableWidgetItem(
                    str(membership.start_date)
                )
            )

            self.membership_table.setItem(
                row,
                2,
                QTableWidgetItem(
                    str(membership.end_date)
                )
            )

            self.membership_table.setItem(
                row,
                3,
                QTableWidgetItem(
                    membership.status
                )
            )

            self.membership_table.setItem(
                row,
                4,
                QTableWidgetItem(
                    str(membership.plan.price)
                )
            )

        self.membership_table.resizeColumnsToContents()