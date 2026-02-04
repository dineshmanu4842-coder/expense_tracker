# ui/view_expense.py
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
    QTableWidget, QTableWidgetItem, QComboBox, QLabel, QMessageBox
)
from PyQt5.QtCore import Qt
from models import get_expenses, delete_expense, get_total_amount
from utils.helpers import format_date, get_category_emoji

class ViewExpenseWindow(QWidget):
    def __init__(self, user_id, parent=None):
        super().__init__(parent)
        self.user_id = user_id
        self.setWindowTitle("View Expenses")

        # Layouts
        layout = QVBoxLayout()
        filter_layout = QHBoxLayout()

        # Category filter
        self.category_filter = QComboBox()
        self.category_filter.addItem("All")
        self.category_filter.addItems(["Food", "Transport", "Shopping", "Bills", "Entertainment", "Health", "Other"])
        filter_layout.addWidget(QLabel("Filter by Category:"))
        filter_layout.addWidget(self.category_filter)

        # Filter button
        self.filter_btn = QPushButton("Apply Filter")
        self.filter_btn.clicked.connect(self.load_expenses)
        filter_layout.addWidget(self.filter_btn)

        layout.addLayout(filter_layout)

        # Table
        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels(["ID", "Amount", "Category", "Note", "Payment Method", "Date"])
        self.table.setSelectionBehavior(self.table.SelectRows)
        layout.addWidget(self.table)

        # Buttons
        btn_layout = QHBoxLayout()
        self.delete_btn = QPushButton("Delete Selected")
        self.delete_btn.clicked.connect(self.delete_selected)
        btn_layout.addWidget(self.delete_btn)

        self.summary_btn = QPushButton("Show Total")
        self.summary_btn.clicked.connect(self.show_total)
        btn_layout.addWidget(self.summary_btn)

        layout.addLayout(btn_layout)
        self.setLayout(layout)

        # Load initial data
        self.load_expenses()

    def load_expenses(self):
        """Load expenses into table with optional filter."""
        category = None if self.category_filter.currentText() == "All" else self.category_filter.currentText()
        expenses = get_expenses(self.user_id, category=category)

        self.table.setRowCount(0)
        for row_idx, exp in enumerate(expenses):
            self.table.insertRow(row_idx)
            self.table.setItem(row_idx, 0, QTableWidgetItem(str(exp[0])))  # ID
            self.table.setItem(row_idx, 1, QTableWidgetItem(str(exp[1])))  # Amount
            self.table.setItem(row_idx, 2, QTableWidgetItem(f"{get_category_emoji(exp[2])} {exp[2]}"))  # Category + emoji
            self.table.setItem(row_idx, 3, QTableWidgetItem(exp[3] if exp[3] else ""))  # Note
            self.table.setItem(row_idx, 4, QTableWidgetItem(exp[4]))  # Payment Method
            self.table.setItem(row_idx, 5, QTableWidgetItem(format_date(exp[5])))  # Date

    def delete_selected(self):
        """Delete selected expense."""
        selected = self.table.currentRow()
        if selected < 0:
            QMessageBox.warning(self, "Warning", "Please select a row to delete.")
            return

        expense_id = int(self.table.item(selected, 0).text())
        delete_expense(expense_id)
        QMessageBox.information(self, "Deleted", f"Expense ID {expense_id} deleted.")
        self.load_expenses()

    def show_total(self):
        """Show total amount spent."""
        total = get_total_amount(self.user_id)
        QMessageBox.information(self, "Total Expenses", f"Total Amount Spent: {total}")