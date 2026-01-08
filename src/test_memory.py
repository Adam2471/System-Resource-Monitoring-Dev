from core.memory import MemoryMonitor

mem = MemoryMonitor()

print("RAM Usage (%)   :", mem.get_usage_percent(), "%")
print("RAM Total (GB)  :", mem.get_total_gb())
print("RAM Used (GB)   :", mem.get_used_gb())
print("RAM Available   :", mem.get_available_gb())

print("\nSnapshot:")
print(mem.snapshot())
