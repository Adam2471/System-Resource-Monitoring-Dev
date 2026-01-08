from PySide6.QtWidgets import (
    QWidget, QLabel, QGridLayout, QApplication
)
from PySide6.QtCore import QTimer

from src.core.cpu import CPUMonitor
from src.core.memory import MemoryMonitor
from src.core.disk import DiskMonitor
from src.core.network import NetworkMonitor
from src.services.logger import ResourceLogger

from src.ui.widgets.realtime_chart import RealtimeChart
from src.ui.widgets.resource_card import ResourceCard
from src.ui.widgets.theme_toggle import ThemeToggle
from src.ui.styles.theme_loader import load_theme

from src.config.settings_manager import load_settings, save_settings
from src.config.app_config import UPDATE_INTERVAL_MS

from src.ui.widgets.status_bar import StatusBar
from src.core.thresholds import get_level

class Dashboard(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("System Resource Monitor")

        # Ukuran awal, bisa diubah user
        self.resize(600, 650)
        self.setMinimumSize(500, 500)  # optional
        self.setMaximumSize(1400, 1000)  # optional
        # === BACKEND ===
        self.cpu = CPUMonitor()
        self.mem = MemoryMonitor()
        self.disk = DiskMonitor()
        self.net = NetworkMonitor()
        self.logger = ResourceLogger()

        # === LOAD SETTINGS SEKALI SAJA ===
        self.settings = load_settings()
        self.current_theme = self.settings.get("theme", "dark")

        self._build_ui()

        # === APPLY THEME SETELAH UI ADA ===
        self._apply_theme(self.current_theme)
        self.theme_toggle.setCurrentText(self.current_theme.capitalize())

        self._start_timer()

    def _build_ui(self):
        grid = QGridLayout(self)
        grid.setSpacing(10)

        title = QLabel("System Resource Monitor")
        title.setStyleSheet("font-size: 20px; font-weight: bold;")
        grid.addWidget(title, 0, 0, 1, 2)

        self.cpu_card = ResourceCard("CPU Usage")
        self.mem_card = ResourceCard("Memory Usage")
        self.disk_card = ResourceCard("Disk Usage")
        self.net_up_card = ResourceCard("Upload Speed", "KB/s")
        self.net_down_card = ResourceCard("Download Speed", "KB/s")

        # grid.addWidget(self.cpu_card, 1, 0)
        # grid.addWidget(self.mem_card, 1, 1)
        # grid.addWidget(self.disk_card, 2, 0)
        # grid.addWidget(self.net_up_card, 2, 1)
        # grid.addWidget(self.net_down_card, 3, 0, 1, 2)
        grid.addWidget(self.cpu_card, 1, 0)
        grid.addWidget(self.mem_card, 1, 1)
        grid.addWidget(self.disk_card, 2, 0)
        grid.addWidget(self.net_up_card, 2, 1)
        grid.addWidget(self.net_down_card, 3, 0, 1, 2)

        self.cpu_chart = RealtimeChart("CPU Usage (%)")
        self.mem_chart = RealtimeChart("Memory Usage (%)")

        grid.addWidget(self.cpu_chart, 4, 0, 1, 2)
        grid.addWidget(self.mem_chart, 5, 0, 1, 2)

        self.theme_toggle = ThemeToggle()
        self.theme_toggle.themeChanged.connect(self._change_theme)
        grid.addWidget(self.theme_toggle, 0, 1)

        self.status_bar = StatusBar()
        grid.addWidget(self.status_bar, 6, 0, 1, 2)


    # === SATU-SATUNYA METHOD THEME ===
    def _apply_theme(self, theme_name: str):
        qss = load_theme(theme_name)
        if qss:
            QApplication.instance().setStyleSheet(qss)

    def _change_theme(self, theme_name: str):
        theme_name = theme_name.lower()

        self._apply_theme(theme_name)

        self.settings["theme"] = theme_name
        save_settings(self.settings)

        self.status_bar.set_theme(theme_name)


    def _start_timer(self):
        self.timer = QTimer(self)
        self.timer.timeout.connect(self._update)
        self.timer.start(UPDATE_INTERVAL_MS)

    def _update(self):
        cpu = self.cpu.get_usage()
        mem = self.mem.get_usage_percent()
        disk = self.disk.get_usage_percent()
        up, down = self.net.get_speed_kbps()

        self.cpu_card.update_value(cpu)
        self.mem_card.update_value(mem)
        self.disk_card.update_value(disk)
        self.net_up_card.update_value(up, "KB/s")
        self.net_down_card.update_value(down, "KB/s")

        self.cpu_chart.add_point(cpu)
        self.mem_chart.add_point(mem)

        self.logger.log(cpu, mem, disk, up, down)
        self.status_bar.update_time()

        cpu_level = get_level(cpu, 70, 90)
        mem_level = get_level(mem, 70, 90)
        disk_level = get_level(disk, 80, 90)

        self.cpu_card.set_level(cpu_level)
        self.mem_card.set_level(mem_level)
        self.disk_card.set_level(disk_level)

        if cpu_level == "critical" or mem_level == "critical":
            self.status_bar.set_status(False)
        else:
            self.status_bar.set_status(True)
