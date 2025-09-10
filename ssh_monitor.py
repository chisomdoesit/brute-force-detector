import re
from datetime import datetime
import platform

# On Windows, using a test log file is necessary
# On Linux, you can switch this to "/var/log/auth.log"
LOG_FILE = "test_auth.log"
ALERT_FILE = "alerts.txt"
FAILED_THRESHOLD = 3  # Block after 3 failures

failed_attempts = {}

# Regex to find failed SSH attempts in logs
pattern = re.compile(r"Failed password.*from (\d+\.\d+\.\d+\.\d+)")

def log_alert(message):
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(ALERT_FILE, "a") as f:
        f.write(f"{ts} - {message}\n")
    print(message)

def block_ip(ip):
    system = platform.system()
    if system == "Windows":
        # Simulate blocking on Windows
        log_alert(f"[SIMULATED BLOCK] {ip} (Windows system)")
    else:
        # Real blocking on Linux
        import subprocess
        try:
            subprocess.run(
                ["sudo", "iptables", "-A", "INPUT", "-s", ip, "-j", "DROP"],
                check=True
            )
            log_alert(f"[BLOCKED] {ip}")
        except Exception as e:
            log_alert(f"Failed to block {ip}: {e}")

def monitor():
    log_alert("Monitoring SSH log for brute-force attempts...")
    try:
        with open(LOG_FILE, "r") as f:
            for line in f:
                match = pattern.search(line)
                if match:
                    ip = match.group(1)
                    failed_attempts[ip] = failed_attempts.get(ip, 0) + 1

                    if failed_attempts[ip] == FAILED_THRESHOLD:
                        log_alert(f"[ALERT] {ip} failed {FAILED_THRESHOLD} times")
                        block_ip(ip)
    except FileNotFoundError:
        log_alert(f"Log file {LOG_FILE} not found. Please create it.")

if __name__ == "__main__":
    monitor()
