# ui/summary_window.py
from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton, QMessageBox
from PyQt5.QtCore import Qt
from models import get_total_amount, get_expenses
from utils.helpers import budget_alert
import matplotlib.pyplot as plt

class SummaryWindow(QWidget):
    def __init__(self, user_id, budget_limit=5000, parent=None):
        super().__init__(parent)
        self.user_id = user_id
        self.budget_limit = budget_limit
        self.setWindowTitle("Expense Summary")

        # Layout
        layout = QVBoxLayout()

        # Total Label
        self.total_label = QLabel()
        self.total_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.total_label)

        # Budget Alert Label
        self.alert_label = QLabel()
        self.alert_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.alert_label)

        # Buttons
        self.refresh_btn = QPushButton("Refresh Summary")
        self.refresh_btn.clicked.connect(self.load_summary)
        layout.addWidget(self.refresh_btn)

        self.chart_btn = QPushButton("Show Category Chart")
        self.chart_btn.clicked.connect(self.show_chart)
        layout.addWidget(self.chart_btn)

        self.setLayout(layout)

        # Load initial summary
        self.load_summary()

    def load_summary(self):
        """Load total expenses and budget alert."""
        total = get_total_amount(self.user_id)
        self.total_label.setText(f"💰 Total Expenses: {total}")
        self.alert_label.setText(budget_alert(total, self.budget_limit))

    def show_chart(self):
        """Show category-wise pie chart."""
        expenses = get_expenses(self.user_id)
        if not expenses:
            QMessageBox.information(self, "No Data", "No expenses to show chart.")
            return

        # Prepare category totals
        category_totals = {}
        for exp in expenses:
            category = exp[2]
            amount = exp[1]
            category_totals[category] = category_totals.get(category, 0) + amount

        # Plot pie chart
        plt.figure(figsize=(6, 6))
        plt.pie(category_totals.values(), labels=category_totals.keys(), autopct="%1.1f%%")
        plt.title("Expenses by Category")
        plt.show()