import psutil
from datetime import datetime

CPU_THRESHOLD = 80
MEMORY_THRESHOLD = 80
DISK_THRESHOLD = 80
PROCESS_THRESHOLD = 300

cpu = psutil.cpu_percent(interval=1)
memory = psutil.virtual_memory().percent
disk = psutil.disk_usage("/").percent
processes = len(psutil.pids())

print("=" * 45)
print("SYSTEM HEALTH MONITORING REPORT")
print("Date:", datetime.now())
print("=" * 45)

def check_health(name, value, threshold, unit=""):
    print(f"{name}: {value}{unit}")

    if value > threshold:
        print(f"ALERT: High {name}!")
    else:
        print("Status: Normal")

check_health("CPU Usage", cpu, CPU_THRESHOLD, "%")
check_health("Memory Usage", memory, MEMORY_THRESHOLD, "%")
check_health("Disk Usage", disk, DISK_THRESHOLD, "%")
check_health("Running Processes", processes, PROCESS_THRESHOLD)

print("=" * 45)
print("Monitoring completed successfully.")
