import sys
from PySide6.QtWidgets import QApplication
from app.ui.dashboard import Dashboard


def load_styles(app):
    with open("app/assets/styles/dark.qss", "r", encoding="utf-8") as f:
        app.setStyleSheet(f.read())


def run_app():
    app = QApplication(sys.argv)
    load_styles(app)

    window = Dashboard()
    window.show()

    sys.exit(app.exec())