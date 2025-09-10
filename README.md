**Features**

* Parses SSH logs for failed login attempts
* Detects brute-force attacks after 3 failed attempts from the same IP
* Logs alerts to 'alerts.txt' with timestamps
* Cross-platform:

&nbsp;   - Linux: uses 'iptables' to block attacker

&nbsp;   - Windows: simulates blocking with an alert message



**Files** 

* ssh\_monitor.py -> main detection script
* test\_auth.log -> sample SSH log file (Windows testing)
* alerts.txt -> generated log of alerts and blocks



**Usage**

1. **Clone repo**
1. 
**"git clone** https://github.com/chisomdoesit/brute-force-detector.git**"**

"**cd** brute-force-detector"



**2. Create a test log file (Windows)**

save as "test\_auth.log"



**3. Run the script**

**"python** ssh\_monitor.py"



**4. Check results**

open 'alerts.txt'



**Notes**

1. On Linux servers, set LOG\_FILE = "/var/log/auth.log" in the script for real SSH monitoring



2\. Requires sudo privileges for blocking IPs on Linux.



3\. This is for educational purpose only, do not use in production without modifications.

