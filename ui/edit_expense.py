# ui/edit_expense.py
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QFormLayout, QLineEdit, QComboBox,
    QPushButton, QMessageBox, QDateEdit
)
from PyQt5.QtCore import QDate
from models import get_expenses, add_expense, delete_expense
from utils.helpers import get_today

class EditExpenseWindow(QWidget):
    def __init__(self, user_id, expense_id, parent=None):
        super().__init__(parent)
        self.user_id = user_id
        self.expense_id = expense_id
        self.setWindowTitle("Edit Expense")
        self.setFixedSize(400, 350)

        # Layouts
        layout = QVBoxLayout()
        form_layout = QFormLayout()

        # Amount
        self.amount_input = QLineEdit()
        form_layout.addRow("Amount:", self.amount_input)

        # Category
        self.category_input = QComboBox()
        self.category_input.addItems(["Food", "Transport", "Shopping", "Bills", "Entertainment", "Health", "Other"])
        form_layout.addRow("Category:", self.category_input)

        # Note
        self.note_input = QLineEdit()
        form_layout.addRow("Note:", self.note_input)

        # Payment Method
        self.payment_input = QComboBox()
        self.payment_input.addItems(["Cash", "Card", "UPI", "NetBanking"])
        form_layout.addRow("Payment Method:", self.payment_input)

        # Date
        self.date_input = QDateEdit()
        self.date_input.setCalendarPopup(True)
        self.date_input.setDate(QDate.currentDate())
        form_layout.addRow("Date:", self.date_input)

        layout.addLayout(form_layout)

        # Buttons
        self.save_btn = QPushButton("Save Changes")
        self.save_btn.clicked.connect(self.save_changes)
        layout.addWidget(self.save_btn)

        self.setLayout(layout)

        # Load existing expense data
        self.load_expense()

    def load_expense(self):
        """Load existing expense details into form."""
        expenses = get_expenses(self.user_id)
        exp = next((e for e in expenses if e[0] == self.expense_id), None)
        if exp:
            self.amount_input.setText(str(exp[1]))
            self.category_input.setCurrentText(exp[2])
            self.note_input.setText(exp[3] if exp[3] else "")
            self.payment_input.setCurrentText(exp[4])
            self.date_input.setDate(QDate.fromString(exp[5], "yyyy-MM-dd"))

    def save_changes(self):
        """Update expense by deleting old and inserting new record."""
        try:
            amount = float(self.amount_input.text())
            category = self.category_input.currentText()
            note = self.note_input.text()
            payment_method = self.payment_input.currentText()
            date = self.date_input.date().toString("yyyy-MM-dd")

            # Delete old record
            delete_expense(self.expense_id)

            # Insert updated record
            add_expense(self.user_id, amount, category, note, payment_method, date)

            QMessageBox.information(self, "Success", "Expense updated successfully!")
            self.close()
        except Exception as e:
            QMessageBox.warning(self, "Error", f"Failed to update expense: {e}")