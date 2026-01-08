# -------------------------------------------------
# dashboard.py
# GUI utama System Resource Monitor
# -------------------------------------------------

import tkinter as tk
from tkinter import ttk

from src.core.cpu import CPUMonitor
from src.core.memory import MemoryMonitor
from src.core.disk import DiskMonitor
from src.core.network import NetworkMonitor

from src.services.logger import ResourceLogger


class Dashboard(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("System Resource Monitor")
        self.geometry("700x700")
        self.resizable(False, False)

        # === INIT MONITOR ===
        self.cpu_monitor = CPUMonitor()
        self.memory_monitor = MemoryMonitor()
        self.disk_monitor = DiskMonitor()
        self.network_monitor = NetworkMonitor()
        
        self.logger = ResourceLogger()

        self._build_ui()
        self._update_data()

    def _build_ui(self):
        container = ttk.Frame(self, padding=15)
        container.pack(fill="both", expand=True)

        title = ttk.Label(
            container,
            text="System Resource Monitor",
            font=("Segoe UI", 14, "bold")
        )
        title.pack(pady=(0, 15))

        self.labels = {}

        resources = [
            ("CPU Usage", "%"),
            ("Memory Usage", "%"),
            ("Disk Usage", "%"),
            ("Upload Speed", "KB/s"),
            ("Download Speed", "KB/s"),
        ]

        for name, unit in resources:
            row = ttk.Frame(container)
            row.pack(fill="x", pady=5)

            lbl_name = ttk.Label(row, text=name, width=18)
            lbl_name.pack(side="left")

            lbl_value = ttk.Label(row, text=f"0 {unit}")
            lbl_value.pack(side="right")

            self.labels[name] = lbl_value

    def _update_data(self):
        # === GET DATA ===
        cpu = self.cpu_monitor.get_usage()
        ram = self.memory_monitor.get_usage_percent()
        disk = self.disk_monitor.get_usage_percent()
        upload, download = self.network_monitor.get_speed_kbps()
        
        # === UPDATE UI ===
        self.labels["CPU Usage"].config(text=f"{cpu:.1f} %")
        self.labels["Memory Usage"].config(text=f"{ram:.1f} %")
        self.labels["Disk Usage"].config(text=f"{disk:.1f} %")
        self.labels["Upload Speed"].config(text=f"{upload:.2f} KB/s")
        self.labels["Download Speed"].config(text=f"{download:.2f} KB/s")

        # === LOG ===
        self.logger.log(cpu, ram, disk, upload, download)

        self.after(1000, self._update_data)


if __name__ == "__main__":
    app = Dashboard()
    app.mainloop()
