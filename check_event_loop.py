import os

def scan_files(base_dir="ui"):
    issues = []
    for root, _, files in os.walk(base_dir):
        for file in files:
            if file.endswith(".py"):
                path = os.path.join(root, file)
                with open(path, "r", encoding="utf-8") as f:
                    content = f.read()
                    if "QApplication" in content or "app.exec" in content:
                        issues.append(path)
    return issues

if __name__ == "__main__":
    base_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ui")
    bad_files = scan_files(base_dir)
    if bad_files:
        print("⚠️ Event loop found in these files (remove QApplication/app.exec_()):")
        for f in bad_files:
            print(" -", f)
    else:
        print("✅ No extra event loop found. Only main.py should have QApplication/app.exec_().")