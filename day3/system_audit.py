import json
import os
import platform
import shutil
import subprocess
from datetime import datetime


class SystemAuditor:
    """MacBook ke CPU, RAM, aur Disk metrics collect karke JSON export karne wali 
class."""

    def __init__(self, threshold=80):
        # Constructor: object bante hi hostname aur threshold set karega
        self.hostname = platform.node()
        self.os_name = platform.system()
        self.threshold = threshold
        self.report = {}

    def get_disk_usage(self):
        # shutil module se root '/' drive ka total aur used space nikalna
        try:
            total, used, free = shutil.disk_usage("/")
            percent = round((used / total) * 100, 2)
            return percent
        except Exception as e:
            print(f"[Disk Error]: {e}")
            return 0.0

    def get_cpu_usage(self):
        # macOS 'top' command ko Python se run karke CPU % parse karna
        try:
            cmd = "top -l 1 | grep 'CPU usage' | awk '{print $3 + $5}'"
            output = subprocess.check_output(cmd, shell=True, text=True).strip()
            return round(float(output), 2)
        except Exception as e:
            print(f"[CPU Error]: {e}")
            return 0.0

    def get_ram_usage(self):
        # macOS 'vm_stat' aur 'sysctl' se RAM % calculate karna
        try:
            active_cmd = "vm_stat | grep 'Pages active' | awk '{print $3}' | tr -d '.'"
            wired_cmd = "vm_stat | grep 'Pages wired down' | awk '{print $4}' | tr -d '.'"
            total_cmd = "sysctl -n hw.memsize"

            active_pages = int(subprocess.check_output(active_cmd, shell=True, 
text=True).strip())
            wired_pages = int(subprocess.check_output(wired_cmd, shell=True, 
text=True).strip())
            total_bytes = int(subprocess.check_output(total_cmd, shell=True, 
text=True).strip())

            used_bytes = (active_pages + wired_pages) * 4096
            percent = round((used_bytes / total_bytes) * 100, 2)
            return percent
        except Exception as e:
            print(f"[RAM Error]: {e}")
            return 0.0

    def run_audit(self):
        cpu = self.get_cpu_usage()
        ram = self.get_ram_usage()
        disk = self.get_disk_usage()

        # Warnings list taiyar karo agar koi metric threshold (80%) cross kare
        warnings = []
        if cpu > self.threshold:
            warnings.append(f"High CPU load: {cpu}%")
        if ram > self.threshold:
            warnings.append(f"High RAM usage: {ram}%")
        if disk > self.threshold:
            warnings.append(f"Low Disk space: {disk}% used")

        # Structured Dictionary (jo baad mein JSON banegi)
        self.report = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "host": self.hostname,
            "os": self.os_name,
            "metrics": {
                "cpu_percent": cpu,
                "ram_percent": ram,
                "disk_percent": disk,
            },
            "status": "WARNING" if warnings else "HEALTHY",
            "warnings": warnings,
        }
        return self.report

    def export_json(self, filename="audit_report.json"):
        try:
            with open(filename, "w") as json_file:
                json.dump(self.report, json_file, indent=4)
            print(f"Success: Report saved to {filename}")
        except IOError as e:
            print(f"[File Write Error]: {e}")


# Main execution block
if __name__ == "__main__":
    auditor = SystemAuditor(threshold=80)
    data = auditor.run_audit()
    print(json.dumps(data, indent=4))
    auditor.export_json("audit_report.json")
