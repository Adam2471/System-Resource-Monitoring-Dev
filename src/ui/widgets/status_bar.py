from PySide6.QtWidgets import QWidget, QLabel, QHBoxLayout
from PySide6.QtCore import Qt
import time


class StatusBar(QWidget):
    def __init__(self):
        super().__init__()

        self.status_label = QLabel("🟢 Monitoring aktif")
        self.time_label = QLabel("Update: --:--:--")
        self.theme_label = QLabel("Theme: Dark")

        layout = QHBoxLayout(self)
        layout.setContentsMargins(8, 4, 8, 4)

        layout.addWidget(self.status_label)
        layout.addStretch()
        layout.addWidget(self.time_label)
        layout.addSpacing(15)
        layout.addWidget(self.theme_label)

        self.setStyleSheet("""
            QLabel {
                font-size: 11px;
                color: #888;
            }
        """)

    def update_time(self):
        now = time.strftime("%H:%M:%S")
        self.time_label.setText(f"Update: {now}")

    def set_theme(self, theme: str):
        self.theme_label.setText(f"Theme: {theme.capitalize()}")

    def set_status(self, active: bool = True):
        if active:
            self.status_label.setText("🟢 Monitoring aktif")
        else:
            self.status_label.setText("🔴 Monitoring berhenti")
