# ui/add_expense.py
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QFormLayout, QLineEdit, QComboBox,
    QPushButton, QMessageBox, QDateEdit
)
from PyQt5.QtCore import QDate
from models import add_expense
from utils.helpers import get_today

class AddExpenseWindow(QWidget):
    def __init__(self, user_id, parent=None):
        super().__init__(parent)
        self.user_id = user_id
        self.setWindowTitle("Add Expense")
        self.setFixedSize(400, 350)

        # Layouts
        layout = QVBoxLayout()
        form_layout = QFormLayout()

        # Amount
        self.amount_input = QLineEdit()
        self.amount_input.setPlaceholderText("Enter amount")
        form_layout.addRow("Amount:", self.amount_input)

        # Category
        self.category_input = QComboBox()
        self.category_input.addItems(["Food", "Transport", "Shopping", "Bills", "Entertainment", "Health", "Other"])
        form_layout.addRow("Category:", self.category_input)

        # Note
        self.note_input = QLineEdit()
        self.note_input.setPlaceholderText("Optional note")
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

        # Save Button
        self.save_btn = QPushButton("Save Expense")
        self.save_btn.clicked.connect(self.save_expense)
        layout.addWidget(self.save_btn)

        self.setLayout(layout)

    def save_expense(self):
        """Save expense to database."""
        try:
            amount = float(self.amount_input.text())
            category = self.category_input.currentText()
            note = self.note_input.text()
            payment_method = self.payment_input.currentText()
            date = self.date_input.date().toString("yyyy-MM-dd")

            add_expense(self.user_id, amount, category, note, payment_method, date)

            QMessageBox.information(self, "Success", "Expense added successfully!")
            self.close()
        except ValueError:
            QMessageBox.warning(self, "Error", "Please enter a valid amount.")
        except Exception as e:
            QMessageBox.warning(self, "Error", f"Failed to add expense: {e}")