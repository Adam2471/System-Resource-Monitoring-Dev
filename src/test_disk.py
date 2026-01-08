from core.disk import DiskMonitor

disk = DiskMonitor()

print("Disk Path       :", disk.path)
print("Disk Usage (%)  :", disk.get_usage_percent(), "%")
print("Disk Total (GB) :", disk.get_total_gb())
print("Disk Used (GB)  :", disk.get_used_gb())
print("Disk Free (GB)  :", disk.get_free_gb())

print("\nSnapshot:")
print(disk.snapshot())
