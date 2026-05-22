# Simple Host-Based Intrusion Detection System (IDS)
# Detects repeated connection attempts that may indicate scanning activity

log_path = "sample_firewall.log"

print("Starting IDS Monitor...\n")

connection_counts = {}

try:
    with open(log_path, "r") as logfile:
        lines = logfile.readlines()

        # Analyse each log entry
        for line in lines:
            parts = line.split()

            # Ensure the line contains enough information
            if len(parts) > 4:

                # Extract source IP address
                ip = parts[4]

                # Count connection attempts from each IP
                if ip not in connection_counts:
                    connection_counts[ip] = 0

                connection_counts[ip] += 1

        alerts_found = 0

        # Detect suspicious behaviour
        for ip in connection_counts:

            # Threshold for suspicious activity
            if connection_counts[ip] >= 3:
                print(f"[ALERT] Possible scanning activity detected from IP: {ip}")
                alerts_found += 1

        if alerts_found == 0:
            print("[OK] No suspicious activity detected.")

except FileNotFoundError:
    print("Log file not found.")