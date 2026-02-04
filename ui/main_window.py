from PyQt5.QtWidgets import QWidget, QVBoxLayout, QPushButton, QLabel
from PyQt5.QtCore import Qt
from ui.add_expense import AddExpenseWindow
from ui.view_expense import ViewExpenseWindow
from ui.summary_window import SummaryWindow
from ui.report_window import ReportWindow
import os

class MainWindow(QWidget):
    def __init__(self, user_id, parent=None):
        super().__init__(parent)
        self.user_id = user_id
        self.setWindowTitle("Expense Tracker - Home")

        layout = QVBoxLayout()

        title = QLabel("🏠 Expense Tracker Home")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)

        # Home Button
        self.home_btn = QPushButton("🏠 Home")
        self.home_btn.setStyleSheet("background-color: #607D8B; color: white; font-weight: bold; border-radius: 6px; padding: 8px;")
        self.home_btn.clicked.connect(self.go_home)
        layout.addWidget(self.home_btn)

        self.add_btn = QPushButton("➕ Add Expense")
        self.add_btn.clicked.connect(self.open_add_expense)
        layout.addWidget(self.add_btn)

        self.view_btn = QPushButton("📋 View Expenses")
        self.view_btn.clicked.connect(self.open_view_expense)
        layout.addWidget(self.view_btn)

        self.summary_btn = QPushButton("📊 Summary")
        self.summary_btn.clicked.connect(self.open_summary)
        layout.addWidget(self.summary_btn)

        self.report_btn = QPushButton("📑 Reports")
        self.report_btn.clicked.connect(self.open_report)
        layout.addWidget(self.report_btn)

        # Dark Mode Toggle
        self.dark_btn = QPushButton("🌙 Dark Mode")
        self.dark_btn.clicked.connect(self.toggle_dark_mode)
        layout.addWidget(self.dark_btn)

        self.setLayout(layout)
        self.is_dark = False

    # ---------------- Navigation Methods ----------------
    def open_add_expense(self):
        self.add_window = AddExpenseWindow(self.user_id)
        self.add_window.show()

    def open_view_expense(self):
        self.view_window = ViewExpenseWindow(self.user_id)
        self.view_window.show()

    def open_summary(self):
        self.summary_window = SummaryWindow(self.user_id)
        self.summary_window.show()

    def open_report(self):
        self.report_window = ReportWindow(self.user_id)
        self.report_window.show()

    def go_home(self):
        # Home button → refresh MainWindow
        self.close()
        self.new_home = MainWindow(self.user_id)
        self.new_home.show()

    # ---------------- Dark Mode Toggle ----------------
    def toggle_dark_mode(self):
        root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        if self.is_dark:
            with open(os.path.join(root_dir, "styles.qss"), "r") as f:
                self.setStyleSheet(f.read())
            self.is_dark = False
        else:
            with open(os.path.join(root_dir, "dark.qss"), "r") as f:
                self.setStyleSheet(f.read())
            self.is_dark = True