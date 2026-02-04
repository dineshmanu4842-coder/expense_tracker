import sys
from PyQt5.QtWidgets import QApplication

def check_app_instances():
    # अगर QApplication पहले से बना हुआ है तो ये None नहीं होगा
    existing_app = QApplication.instance()
    if existing_app is not None:
        print("⚠️ Warning: QApplication पहले से चल रहा है!")
    else:
        print("✅ Safe: अभी तक QApplication नहीं बना है।")

if __name__ == "__main__":
    check_app_instances()

    # अब नया QApplication बनाओ
    app = QApplication(sys.argv)
    print("✅ नया QApplication object बना।")

    # दोबारा check करो
    check_app_instances()