import time
from services.logger import ResourceLogger

logger = ResourceLogger()

print("Menulis log contoh...")

for i in range(3):
    logger.log(
        cpu=25.5 + i,
        ram=60.0 + i,
        disk=45.0,
        upload_kbps=1.2 * i,
        download_kbps=5.8 * i
    )
    time.sleep(1)

print("Log selesai.")
