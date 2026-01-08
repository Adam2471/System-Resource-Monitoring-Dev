# -------------------------------------------------
# disk.py
# Modul monitoring Disk / Storage
# -------------------------------------------------

import psutil
import platform


class DiskMonitor:
    def __init__(self, path=None):
        """
        path:
        - Windows  : "C:\\"
        - Linux    : "/"
        """
        if path:
            self.path = path
        else:
            self.path = self._detect_default_path()

    def _detect_default_path(self):
        """
        Menentukan path disk default berdasarkan OS
        """
        if platform.system().lower() == "windows":
            return "C:\\"
        return "/"

    def get_usage_percent(self):
        """
        Mengembalikan persentase penggunaan disk
        """
        return psutil.disk_usage(self.path).percent

    def get_total_gb(self):
        """
        Mengembalikan total disk dalam GB
        """
        total_bytes = psutil.disk_usage(self.path).total
        return round(total_bytes / (1024 ** 3), 2)

    def get_used_gb(self):
        """
        Mengembalikan disk terpakai dalam GB
        """
        used_bytes = psutil.disk_usage(self.path).used
        return round(used_bytes / (1024 ** 3), 2)

    def get_free_gb(self):
        """
        Mengembalikan disk bebas dalam GB
        """
        free_bytes = psutil.disk_usage(self.path).free
        return round(free_bytes / (1024 ** 3), 2)

    def snapshot(self):
        """
        Ringkasan penggunaan disk
        """
        d = psutil.disk_usage(self.path)
        return {
            "path": self.path,
            "percent": d.percent,
            "total_gb": round(d.total / (1024 ** 3), 2),
            "used_gb": round(d.used / (1024 ** 3), 2),
            "free_gb": round(d.free / (1024 ** 3), 2),
        }
