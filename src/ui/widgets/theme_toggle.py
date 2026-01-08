from PySide6.QtWidgets import QComboBox
from PySide6.QtCore import Signal


class ThemeToggle(QComboBox):
    themeChanged = Signal(str)

    def __init__(self):
        super().__init__()

        self.addItem("Dark")
        self.addItem("Light")

        self.setToolTip("Ganti tema aplikasi (Light / Dark)")


        self.currentTextChanged.connect(
            lambda text: self.themeChanged.emit(text.lower())
        )
