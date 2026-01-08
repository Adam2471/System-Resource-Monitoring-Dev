# -------------------------------------------------
# paths.py
# Utility untuk manajemen path project
# -------------------------------------------------

import os
import sys


def get_base_dir():
    """
    Mengembalikan base directory project.
    Aman untuk development & PyInstaller (.exe)
    """
    if hasattr(sys, "_MEIPASS"):
        return sys._MEIPASS
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


BASE_DIR = get_base_dir()


def asset_path(*paths):
    """
    Menghasilkan path ke folder assets
    Contoh: asset_path("icons", "logo.ico")
    """
    return os.path.join(BASE_DIR, "assets", *paths)


def log_path(filename):
    """
    Path aman untuk file log
    """
    log_dir = os.path.join(BASE_DIR, "logs")
    os.makedirs(log_dir, exist_ok=True)
    return os.path.join(log_dir, filename)
