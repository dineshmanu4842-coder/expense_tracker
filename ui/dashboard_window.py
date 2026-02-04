from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QListWidget, QPushButton
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from models import get_total_amount, get_expenses

class DashboardWindow(QWidget):
    def __init__(self, user_id, parent=None):
        super().__init__(parent)
        self.user_id = user_id
        self.setWindowTitle("Dashboard")
        self.setFixedSize(700, 500)

        layout = QVBoxLayout()

        # Total Expense Label
        self.total_label = QLabel("Total Expenses: ₹0")
        layout.addWidget(self.total_label)

        # Expense List
        self.expense_list = QListWidget()
        layout.addWidget(self.expense_list)

        # Chart Area
        self.figure = Figure(figsize=(5, 3))
        self.canvas = FigureCanvas(self.figure)
        layout.addWidget(self.canvas)

        # Refresh Button
        self.refresh_btn = QPushButton("🔄 Refresh Dashboard")
        self.refresh_btn.clicked.connect(self.load_data)
        layout.addWidget(self.refresh_btn)

        self.setLayout(layout)

        # Load initial data
        self.load_data()

    def load_data(self):
        # Get total amount
        total = get_total_amount(self.user_id)
        self.total_label.setText(f"Total Expenses: ₹{total}")

        # Get all expenses
        expenses = get_expenses(self.user_id)
        self.expense_list.clear()
        category_totals = {}

        for exp in expenses:
            exp_id, amount, category, date, notes = exp
            self.expense_list.addItem(f"₹{amount} | {category} | {date} | {notes}")

            # Category-wise sum
            category_totals[category] = category_totals.get(category, 0) + amount

        # Plot chart
        self.plot_chart(category_totals)

    def plot_chart(self, category_totals):
        self.figure.clear()
        ax = self.figure.add_subplot(111)

        categories = list(category_totals.keys())
        amounts = list(category_totals.values())

        ax.bar(categories, amounts, color="skyblue")
        ax.set_title("Expenses by Category")
        ax.set_ylabel("Amount (₹)")
        ax.set_xlabel("Category")

        self.canvas.draw()