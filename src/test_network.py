import time
from core.network import NetworkMonitor

net = NetworkMonitor()

print("Ambil data pertama (inisialisasi)...")
time.sleep(1)

for i in range(5):
    upload, download = net.get_speed_kbps()
    print(f"[{i+1}] Upload: {upload} KB/s | Download: {download} KB/s")
    time.sleep(1)
