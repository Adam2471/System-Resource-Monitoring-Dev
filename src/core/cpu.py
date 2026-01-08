# -------------------------------------------------
# cpu.py
# Modul monitoring CPU
# -------------------------------------------------

import psutil
import time


class CPUMonitor:
    def __init__(self, interval=1):
        """
        interval: waktu sampling CPU (detik)
        """
        self.interval = interval

    def get_usage(self):
        """
        Mengembalikan penggunaan CPU dalam persen
        """
        return psutil.cpu_percent(interval=None)

    def get_core_count(self, logical=True):
        """
        Mengembalikan jumlah core CPU
        """
        return psutil.cpu_count(logical=logical)

    def get_frequency(self):
        """
        Mengembalikan frekuensi CPU (MHz)
        """
        freq = psutil.cpu_freq()
        if freq:
            return freq.current
        return 0.0

    def sample(self):
        """
        Sampling CPU dengan delay
        """
        time.sleep(self.interval)
        return self.get_usage()
