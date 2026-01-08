# -------------------------------------------------
# logger.py
# Logging service (config-driven)
# -------------------------------------------------

import os
import datetime

from src.config.app_config import (
    ENABLE_LOGGING,
    LOG_FOLDER_NAME,
    LOG_FILE_PREFIX
)

from src.utils.paths import BASE_DIR


class ResourceLogger:
    def __init__(self):
        self.enabled = ENABLE_LOGGING

        if not self.enabled:
            return

        self.log_dir = os.path.join(BASE_DIR, LOG_FOLDER_NAME)
        os.makedirs(self.log_dir, exist_ok=True)

        today = datetime.date.today().strftime("%Y-%m-%d")
        self.log_file = os.path.join(
            self.log_dir,
            f"{LOG_FILE_PREFIX}_{today}.log"
        )

    def log(self, cpu, mem, disk, upload, download):
        if not self.enabled:
            return

        now = datetime.datetime.now().strftime("%H:%M:%S")

        line = (
            f"[{now}] "
            f"CPU={cpu:.1f}% | "
            f"MEM={mem:.1f}% | "
            f"DISK={disk:.1f}% | "
            f"UP={upload:.2f} KB/s | "
            f"DOWN={download:.2f} KB/s\n"
        )

        try:
            with open(self.log_file, "a", encoding="utf-8") as f:
                f.write(line)
        except Exception as e:
            # Silent fail (logger must NOT crash app)
            print("Logger error:", e)
