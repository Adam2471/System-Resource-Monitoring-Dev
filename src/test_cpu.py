from core.cpu import CPUMonitor

cpu = CPUMonitor(interval=1)

print("CPU Usage       :", cpu.get_usage(), "%")
print("CPU Cores       :", cpu.get_core_count())
print("CPU Frequency   :", cpu.get_frequency(), "MHz")
print("CPU Sample (1s) :", cpu.sample(), "%")
