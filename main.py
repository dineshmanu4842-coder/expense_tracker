import sys
import os
from PyQt5.QtWidgets import QApplication
from ui.login_window import LoginWindow

if __name__ == "__main__":
    app = QApplication(sys.argv)

    # Project root path
    root_dir = os.path.dirname(os.path.abspath(__file__))

    # Load default Light Mode stylesheet
    try:
        with open(os.path.join(root_dir, "styles.qss"), "r") as f:
            app.setStyleSheet(f.read())
    except FileNotFoundError:
        print("⚠️ styles.qss not found, running without stylesheet.")

    # Show Login Window
    window = LoginWindow()
    window.show()

    # Run event loop only once
    sys.exit(app.exec_())