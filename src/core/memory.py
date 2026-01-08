# -------------------------------------------------
# memory.py
# Modul monitoring RAM / Memory
# -------------------------------------------------

import psutil


class MemoryMonitor:
    def get_usage_percent(self):
        """
        Mengembalikan persentase penggunaan RAM
        """
        return psutil.virtual_memory().percent

    def get_total_gb(self):
        """
        Mengembalikan total RAM dalam GB
        """
        total_bytes = psutil.virtual_memory().total
        return round(total_bytes / (1024 ** 3), 2)

    def get_used_gb(self):
        """
        Mengembalikan RAM terpakai dalam GB
        """
        used_bytes = psutil.virtual_memory().used
        return round(used_bytes / (1024 ** 3), 2)

    def get_available_gb(self):
        """
        Mengembalikan RAM tersedia dalam GB
        """
        avail_bytes = psutil.virtual_memory().available
        return round(avail_bytes / (1024 ** 3), 2)

    def snapshot(self):
        """
        Mengembalikan ringkasan penggunaan RAM
        """
        mem = psutil.virtual_memory()
        return {
            "percent": mem.percent,
            "total_gb": round(mem.total / (1024 ** 3), 2),
            "used_gb": round(mem.used / (1024 ** 3), 2),
            "available_gb": round(mem.available / (1024 ** 3), 2),
        }
