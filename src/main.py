# -------------------------------------------------
# main.py
# Entry point aplikasi System Resource Monitor
# -------------------------------------------------

import sys
from PySide6.QtWidgets import QApplication

from src.config.app_config import APP_NAME, APP_VERSION, DEFAULT_THEME
from src.ui.dashboard_qt import Dashboard
from src.ui.styles.theme_loader import load_theme


def main():
    app = QApplication(sys.argv)

    app.setApplicationName(APP_NAME)
    app.setApplicationVersion(APP_VERSION)

    # === APPLY THEME ===
    qss = load_theme(DEFAULT_THEME)
    if qss:
        app.setStyleSheet(qss)

    window = Dashboard()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
