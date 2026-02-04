# ui/report_window.py
from PyQt5.QtWidgets import QWidget, QVBoxLayout, QPushButton, QLabel, QMessageBox
from PyQt5.QtCore import Qt
from models import get_expenses
from utils.helpers import export_to_csv, format_date
import matplotlib.pyplot as plt

class ReportWindow(QWidget):
    def __init__(self, user_id, parent=None):
        super().__init__(parent)
        self.user_id = user_id
        self.setWindowTitle("Expense Reports")

        # Layout
        layout = QVBoxLayout()

        # Title
        self.title_label = QLabel("📊 Expense Reports")
        self.title_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.title_label)

        # Buttons
        self.export_btn = QPushButton("Export to CSV")
        self.export_btn.clicked.connect(self.export_report)
        layout.addWidget(self.export_btn)

        self.chart_btn = QPushButton("Show Monthly Chart")
        self.chart_btn.clicked.connect(self.show_monthly_chart)
        layout.addWidget(self.chart_btn)

        self.category_chart_btn = QPushButton("Show Category Chart")
        self.category_chart_btn.clicked.connect(self.show_category_chart)
        layout.addWidget(self.category_chart_btn)

        self.setLayout(layout)

    def export_report(self):
        """Export all expenses to CSV file."""
        expenses = get_expenses(self.user_id)
        if not expenses:
            QMessageBox.information(self, "No Data", "No expenses to export.")
            return

        filepath = export_to_csv(expenses, filename="expense_report.csv")
        QMessageBox.information(self, "Exported", f"Report exported to {filepath}")

    def show_monthly_chart(self):
        """Show monthly expense chart (bar chart)."""
        expenses = get_expenses(self.user_id)
        if not expenses:
            QMessageBox.information(self, "No Data", "No expenses to show chart.")
            return

        # Prepare monthly totals
        monthly_totals = {}
        for exp in expenses:
            date = exp[5]  # date string
            month = date[:7]  # YYYY-MM
            monthly_totals[month] = monthly_totals.get(month, 0) + exp[1]

        plt.figure(figsize=(8, 5))
        plt.bar(monthly_totals.keys(), monthly_totals.values(), color="skyblue")
        plt.title("Monthly Expenses")
        plt.xlabel("Month")
        plt.ylabel("Total Amount")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()

    def show_category_chart(self):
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

        plt.figure(figsize=(6, 6))
        plt.pie(category_totals.values(), labels=category_totals.keys(), autopct="%1.1f%%")
        plt.title("Expenses by Category")
        plt.show()