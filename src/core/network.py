# -------------------------------------------------
# network.py
# Modul monitoring Network
# -------------------------------------------------

import psutil
import time


class NetworkMonitor:
    def __init__(self):
        """
        Inisialisasi counter network
        """
        self._last = psutil.net_io_counters()
        self._last_time = time.time()

    def get_speed_kbps(self):
        """
        Mengembalikan kecepatan upload & download (KB/s)
        """
        current = psutil.net_io_counters()
        current_time = time.time()

        elapsed = current_time - self._last_time
        if elapsed <= 0:
            return 0.0, 0.0

        upload_kbps = (current.bytes_sent - self._last.bytes_sent) / 1024 / elapsed
        download_kbps = (current.bytes_recv - self._last.bytes_recv) / 1024 / elapsed

        self._last = current
        self._last_time = current_time

        return round(upload_kbps, 2), round(download_kbps, 2)

    def snapshot(self):
        """
        Snapshot kecepatan network saat ini
        """
        up, down = self.get_speed_kbps()
        return {
            "upload_kbps": up,
            "download_kbps": down
        }
