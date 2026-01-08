from PySide6.QtWidgets import QFrame, QLabel, QVBoxLayout, QProgressBar
from PySide6.QtCore import Qt


class ResourceCard(QFrame):
    def __init__(self, title, unit="%", parent=None):
        super().__init__(parent)

        self.setObjectName("card")
        self.setFixedHeight(120)

        self.title = QLabel(title)
        self.title.setAlignment(Qt.AlignLeft)

        self.value = QLabel(f"0 {unit}")
        self.value.setAlignment(Qt.AlignRight)
        self.value.setStyleSheet("font-size: 18px; font-weight: bold;")

        self.progress = QProgressBar()
        self.progress.setRange(0, 100)
        self.progress.setValue(0)

        layout = QVBoxLayout(self)
        layout.addWidget(self.title)
        layout.addWidget(self.value)
        layout.addWidget(self.progress)

        self.setToolTip(f"Menampilkan {title} secara real-time")

        self.setStyleSheet("""
        QWidget {
            border-radius: 10px;
        }
        QWidget:hover {
            background-color: rgba(255, 255, 255, 0.03);
        }
        """)

    def update_value(self, value, unit="%"):
        self.value.setText(f"{value:.1f} {unit}")
        self.progress.setValue(int(value))

    def set_level(self, level: str):
        colors = {
            "normal": "#4CAF50",    # green
            "warning": "#FFC107",   # yellow
            "critical": "#F44336",  # red
        }

        color = colors.get(level, "#4CAF50")

        self.value.setStyleSheet(
            f"color: {color}; font-weight: bold;"
        )
