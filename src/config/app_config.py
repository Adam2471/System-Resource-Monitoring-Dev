# -------------------------------------------------
# app_config.py
# Konfigurasi global aplikasi
# -------------------------------------------------

# === APLIKASI ===
APP_NAME = "System Resource Monitor"
APP_VERSION = "2.0.0-dev"

# === UPDATE INTERVAL (ms) ===
UPDATE_INTERVAL_MS = 1000  # 1 detik

# === CHART ===
CHART_MAX_POINTS = 60      # jumlah titik history
CHART_Y_MIN = 0
CHART_Y_MAX = 100

# === LOGGING ===
ENABLE_LOGGING = True
LOG_FOLDER_NAME = "logs"
LOG_FILE_PREFIX = "resource"

# === THEME ===
DEFAULT_THEME = "dark"    # "dark" | "light"

# === ALERT (untuk fase berikutnya) ===
CPU_ALERT_THRESHOLD = 90  # %
MEMORY_ALERT_THRESHOLD = 90  # %
